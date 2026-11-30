# Copyright 2026 Agilex Robotics
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""RViz visualization for Lookie Neo/Trio models."""

import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Optional

import yaml
from ament_index_python.packages import get_package_share_path

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.conditions import IfCondition, UnlessCondition
from launch.logging import get_logger
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

MODELS = tuple(sorted(
    p.stem for p in (get_package_share_path('lookie_description') / 'urdf').glob('*.urdf')
))


def _initial_config(model: str, pkg_path: Path) -> Optional[Path]:
    """Return the only config/<head>_initial.yaml whose <head> starts the model name."""
    # <head> must equal the model name or be followed by '_' in it. No match, or several
    # matches (names too short or off the naming rules), return None so the caller keeps
    # the default all-zero pose.
    bases = [
        p.name.removesuffix('_initial.yaml') for p in (pkg_path / 'config').glob('*_initial.yaml')
    ]
    matches = sorted(base for base in bases if model == base or model.startswith(base + '_'))
    if len(matches) != 1:
        get_logger('display.launch').warning(
            f'model {model!r} matches initial YAMLs {matches}, need exactly one; '
            'using all-zero pose')
        return None
    return pkg_path / 'config' / f'{matches[0]}_initial.yaml'


def _is_collision(model: str) -> bool:
    return 'collision' in model.split('_')


def _rviz_config_path_with_ns(template_path: str, ns: str, root_frame: str = 'world') -> str:
    """Patch Fixed Frame for the model root and optional namespace."""
    if not ns and root_frame == 'world':
        return template_path
    text = Path(template_path).read_text(encoding='utf-8')
    fixed_frame = f'{ns}/{root_frame}' if ns else root_frame
    text = text.replace('Fixed Frame: world', f'Fixed Frame: {fixed_frame}')
    text = text.replace('TF Prefix: ""', f'TF Prefix: "{ns}"')
    tmp = tempfile.NamedTemporaryFile(
        mode='w',
        suffix='.rviz',
        prefix=f'display_{ns}_',
        delete=False,
        encoding='utf-8',
    )
    tmp.write(text)
    tmp.close()
    return tmp.name


def _load_initial_zeros(model: str, pkg_path: Path, initial: str = '') -> dict:
    if initial:
        path = Path(initial)
        if not path.is_absolute():
            raise ValueError(f'initial must be an absolute path, got {initial!r}')
    else:
        path = _initial_config(model, pkg_path)
        if path is None:
            return {}
    if not path.is_file():
        raise FileNotFoundError(f'initial positions file not found: {path}')
    data = yaml.safe_load(path.read_text(encoding='utf-8'))
    if not isinstance(data, dict) or 'zeros' not in data:
        raise ValueError(f'expected top-level "zeros" mapping in {path}')
    zeros = data['zeros']
    if not isinstance(zeros, dict):
        raise ValueError(f'"zeros" must be a mapping in {path}')
    urdf_path = pkg_path / 'urdf' / f'{model}.urdf'
    joint_names = {joint.get('name') for joint in ET.parse(urdf_path).getroot().findall('joint')}
    return {str(k): float(v) for k, v in zeros.items() if str(k) in joint_names}


def _setup(context, *args, **kwargs):
    model = LaunchConfiguration('model').perform(context)
    if model not in MODELS:
        raise RuntimeError(f'Unknown model {model!r}, choose from {MODELS}')

    namespace = LaunchConfiguration('namespace').perform(context).strip()
    pkg_path = Path(get_package_share_path('lookie_description'))
    urdf_path = pkg_path / 'urdf' / f'{model}.urdf'
    if not urdf_path.is_file():
        raise FileNotFoundError(f'URDF not found: {urdf_path}')

    robot_description = urdf_path.read_text(encoding='utf-8')

    follow = LaunchConfiguration('follow').perform(context) == 'true'
    control = LaunchConfiguration('control').perform(context) == 'true'
    control_topic = LaunchConfiguration('control_topic').perform(context)
    feedback_topic = LaunchConfiguration('feedback_topic').perform(context)

    state_joint_topic = feedback_topic if follow else control_topic
    frame_prefix = f'{namespace}/' if namespace else ''

    rsp_params = {
        'use_sim_time': False,
        'robot_description': robot_description,
    }
    if frame_prefix:
        rsp_params['frame_prefix'] = frame_prefix

    rviz_name = 'display_collision.rviz' if _is_collision(model) else 'display.rviz'
    rviz_template = str(pkg_path / 'rviz' / rviz_name)
    root_frame = LaunchConfiguration('fixed_frame').perform(context).strip().strip('/')
    if not root_frame:
        raise ValueError('fixed_frame must not be empty')
    rviz_cfg = _rviz_config_path_with_ns(rviz_template, namespace, root_frame)

    nodes = [
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            namespace=namespace,
            output='screen',
            parameters=[rsp_params],
            remappings=[('joint_states', state_joint_topic)],
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            condition=IfCondition(LaunchConfiguration('rviz')),
            namespace=namespace,
            output='screen',
            arguments=['-d', rviz_cfg],
            remappings=[('/robot_description', 'robot_description')],
        ),
    ]

    if control:
        jsp_params = {
            'use_sim_time': False,
            'zeros': _load_initial_zeros(
                model, pkg_path, LaunchConfiguration('initial').perform(context).strip()),
        }
        nodes[:0] = [
            Node(
                package='joint_state_publisher',
                executable='joint_state_publisher',
                namespace=namespace,
                condition=UnlessCondition(LaunchConfiguration('gui')),
                parameters=[jsp_params],
                remappings=[('joint_states', control_topic)],
            ),
            Node(
                package='joint_state_publisher_gui',
                executable='joint_state_publisher_gui',
                namespace=namespace,
                condition=IfCondition(LaunchConfiguration('gui')),
                parameters=[jsp_params],
                remappings=[('joint_states', control_topic)],
            ),
        ]

    return nodes


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument(
            'namespace',
            default_value='',
            description='Node/topic namespace (e.g. fold). TF frame_prefix and RViz '
                        'Fixed Frame / TF Prefix are adjusted automatically.',
        ),
        DeclareLaunchArgument(
            'model',
            default_value='lookie__pf-lookie_trio_r01__ee-revo2std_r01',
            choices=list(MODELS),
            description='URDF variant under urdf/<model>.urdf.',
        ),
        DeclareLaunchArgument(
            'gui',
            default_value='true',
            choices=['true', 'false'],
            description='Use joint_state_publisher_gui sliders when control is enabled.',
        ),
        DeclareLaunchArgument(
            'follow',
            default_value='false',
            choices=['true', 'false'],
            description='When true, robot_state_publisher follows feedback_topic.',
        ),
        DeclareLaunchArgument(
            'control',
            default_value='true',
            choices=['true', 'false'],
            description='When true, start joint_state_publisher(_gui) on control_topic.',
        ),
        DeclareLaunchArgument(
            'control_topic',
            default_value='control/joint_states',
            description='Control topic (relative to namespace), e.g. fold/control/joint_states.',
        ),
        DeclareLaunchArgument(
            'feedback_topic',
            default_value='feedback/joint_states',
            description='Feedback topic (relative to namespace), used when follow:=true.',
        ),
        DeclareLaunchArgument(
            'initial',
            default_value='',
            description='Absolute initial YAML path ("zeros" mapping); empty selects '
                        'config/<model>_initial.yaml.',
        ),
        DeclareLaunchArgument(
            'fixed_frame',
            default_value='base_footprint',
            description='RViz Fixed Frame without the namespace prefix, e.g. odom.',
        ),
        DeclareLaunchArgument(
            'rviz',
            default_value='true',
            choices=['true', 'false'],
            description='Start RViz; robot_state_publisher runs either way.',
        ),
        OpaqueFunction(function=_setup),
    ])
