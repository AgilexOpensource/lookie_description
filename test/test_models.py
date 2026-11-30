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

"""Consistency checks for the URDF models, initial poses and display.launch.py."""

import importlib.util
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest
import yaml

PKG = Path(__file__).resolve().parents[1]
URDFS = sorted((PKG / 'urdf').glob('*.urdf'))
PACKAGE_URI = 'package://lookie_description/'


def _load_launch():
    spec = importlib.util.spec_from_file_location(
        'display_launch', PKG / 'launch' / 'display.launch.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope='module')
def launch():
    return _load_launch()


def test_models_exist():
    assert URDFS


@pytest.mark.parametrize('urdf', URDFS, ids=lambda p: p.stem)
def test_mesh_references_resolve(urdf):
    root = ET.parse(urdf).getroot()
    for mesh in root.iter('mesh'):
        uri = mesh.get('filename')
        assert uri.startswith(PACKAGE_URI), uri
        assert (PKG / uri[len(PACKAGE_URI):]).is_file(), uri


@pytest.mark.parametrize('urdf', URDFS, ids=lambda p: p.stem)
def test_joint_references_resolve(urdf):
    root = ET.parse(urdf).getroot()
    links = {link.get('name') for link in root.findall('link')}
    for joint in root.findall('joint'):
        assert joint.find('parent').get('link') in links, joint.get('name')
        assert joint.find('child').get('link') in links, joint.get('name')


@pytest.mark.parametrize('urdf', URDFS, ids=lambda p: p.stem)
def test_initial_config_matches_urdf(launch, urdf):
    path = launch._initial_config(urdf.stem, PKG)
    assert path is not None, 'no single initial YAML matches ' + urdf.stem
    zeros = yaml.safe_load(path.read_text(encoding='utf-8'))['zeros']
    joints = {
        joint.get('name') for joint in ET.parse(urdf).getroot().findall('joint')
        if joint.get('type') != 'fixed'
    }
    assert set(zeros) <= joints, path.name


@pytest.mark.parametrize('urdf', URDFS, ids=lambda p: p.stem)
def test_initial_config_uses_base_model(launch, urdf):
    base = urdf.stem.removesuffix('_collision')
    assert launch._initial_config(urdf.stem, PKG).name == f'{base}_initial.yaml'


def test_initial_config_head_match(launch, tmp_path):
    config = tmp_path / 'config'
    config.mkdir()
    for name in ('a', 'c', 'c_d'):
        (config / f'{name}_initial.yaml').write_text('zeros: {}\n')
    assert launch._initial_config('a', tmp_path).name == 'a_initial.yaml'
    assert launch._initial_config('a_x', tmp_path).name == 'a_initial.yaml'
    assert launch._initial_config('a_collision_x', tmp_path).name == 'a_initial.yaml'
    assert launch._initial_config('c', tmp_path).name == 'c_initial.yaml'


@pytest.mark.parametrize('model', ['ab', 'c_d', 'c_d_x'])
def test_initial_config_not_exactly_one_uses_zero_pose(launch, tmp_path, model):
    config = tmp_path / 'config'
    config.mkdir()
    for name in ('c', 'c_d'):
        (config / f'{name}_initial.yaml').write_text('zeros: {j: 1.0}\n')
    assert launch._initial_config(model, tmp_path) is None
    assert launch._load_initial_zeros(model, tmp_path) == {}


@pytest.mark.parametrize('model, expected', [
    ('a', False),
    ('a_collision', True),
    ('a_collision_x', True),
    ('a_collisions', False),
])
def test_is_collision(launch, model, expected):
    assert launch._is_collision(model) is expected
