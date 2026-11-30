# lookie_description

[中文](README.zh-CN.md)

URDF models, meshes and RViz visualization for the Lookie Trio and Neo robots, for developers who need the robot description in ROS 2.

## Requirements

Tested on Ubuntu 22.04 with ROS 2 Humble.

## Install

```bash
mkdir -p ~/lookie_ws/src && cd ~/lookie_ws/src
git clone https://github.com/AgilexOpensource/lookie_description.git
cd ~/lookie_ws
source /opt/ros/humble/setup.bash
rosdep install --from-paths src --ignore-src -y
colcon build --packages-select lookie_description
source install/setup.bash
```

## Usage

Show the default model (Trio with Revo2 Standard hand) in RViz with joint sliders:

```bash
ros2 launch lookie_description display.launch.py
```

More examples:

```bash
# Neo with Agx gripper
ros2 launch lookie_description display.launch.py \
  model:=lookie__pf-lookie_neo_r01__ee-agx_gripper_r01

# Collision geometry, loads rviz/display_collision.rviz
ros2 launch lookie_description display.launch.py \
  model:=lookie__pf-lookie_trio_r01__ee-revo2std_r01_collision

# Follow joint feedback from a running robot, no sliders
ros2 launch lookie_description display.launch.py follow:=true control:=false

# Namespace: topics /trio/control/joint_states, Fixed Frame trio/base_footprint
ros2 launch lookie_description display.launch.py namespace:=trio
```

### Launch arguments

| Argument | Default | Description |
| --- | --- | --- |
| `model` | `lookie__pf-lookie_trio_r01__ee-revo2std_r01` | Stem of any `urdf/<model>.urdf` |
| `namespace` | empty | Namespace for nodes, topics and TF `frame_prefix` |
| `gui` | `true` | Use `joint_state_publisher_gui` sliders when `control:=true` |
| `control` | `true` | Start a joint state publisher on `control_topic` |
| `follow` | `false` | `robot_state_publisher` reads `feedback_topic` instead of `control_topic` |
| `control_topic` | `control/joint_states` | Published joint states, relative to the namespace |
| `feedback_topic` | `feedback/joint_states` | Joint feedback used with `follow:=true` |
| `initial` | empty | Absolute path to an initial YAML; empty uses the matching `config/<head>_initial.yaml` |
| `fixed_frame` | `base_footprint` | RViz Fixed Frame without the namespace, e.g. `odom` |
| `rviz` | `true` | Start RViz; `robot_state_publisher` runs either way |

- `model` names are read from the package's installed `urdf/` directory, so every `urdf/*.urdf` file is a valid choice. Unknown names are rejected.
- The initial YAML is the `config/<head>_initial.yaml` whose `<head>` equals the model name or starts it followed by `_`. So `<model>_collision` and any other `_`-suffixed variant use the YAML of `<model>`. Exactly one YAML must match. With none, or several (names too short or off the naming rules), the launch logs a warning and the sliders start at the default all-zero pose.
- A model with a `_collision` part in its name loads the RViz config [rviz/display_collision.rviz](rviz/display_collision.rviz) instead of [rviz/display.rviz](rviz/display.rviz).
- The initial YAML holds a top-level `zeros` mapping of joint name to position; joints not in the URDF are ignored. Sliders start at this pose.
- With `namespace`, the RViz Fixed Frame becomes `<namespace>/<fixed_frame>`. The namespace does not select the model.

> **Safety:** With `control:=true`, the sliders publish the initial pose on `control_topic` immediately. If a robot driver listens on that topic, every joint moves to that pose as soon as the driver accepts commands. Use `control:=false` to only visualize a running robot.

## Models and naming

| Model | Platform | End effector |
| --- | --- | --- |
| `lookie__pf-lookie_trio_r01__ee-revo2std_r01` | Trio r01 | Revo2 Standard hand r01 |
| `lookie__pf-lookie_trio_r01__ee-agx_gripper_r01` | Trio r01 | Agx gripper r01 |
| `lookie__pf-lookie_neo_r01__ee-agx_gripper_r01` | Neo r01 | Agx gripper r01 |
| `lookie__pf-lookie_neo_r01__ee-revo2std_r01` | Neo r01 | Revo2 Standard hand r01 |

Each model has three companion files:

```text
urdf/<model>.urdf
urdf/<model>_collision.urdf
config/<model>_initial.yaml
```

Names follow `lookie__pf-<platform>_r<revision>__ee-<end_effector>_r<revision>`. To add a model, add these three files and rebuild the package; `display.launch.py` picks it up without code changes. See [docs/naming.md](docs/naming.md) for the full naming and revision rules and [CHANGELOG.md](CHANGELOG.md) for release notes. Meshes are in [urdf/meshes](urdf/meshes).

## Build-time generators

Build-time generators are optional plugins. This package names none of them: `package.xml` declares `<group_depend>robot_description_generators</group_depend>`, and `CMakeLists.txt` loads every installed package that registers the ament resource `robot_description_generators` and runs the extensions they register for the ament extension point of the same name. colcon builds such packages first when they are in the workspace; rosdep does not ask for them. A generator added later is picked up by the next build.

## Tests

```bash
colcon test --packages-select lookie_description
colcon test-result --verbose
```

Besides the ament linters, [test/test_models.py](test/test_models.py) checks that every URDF's mesh files and joint links exist, that every model finds its initial YAML and that the YAML only names joints of the URDF.

## License

Apache-2.0, see [LICENSE](LICENSE) and [NOTICE](NOTICE).
