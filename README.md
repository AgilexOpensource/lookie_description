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

## GLB meshes

Optional. The default build installs the DAE and STL meshes only. To also install GLB meshes and `*_glb.urdf` files, install `g++` and `libassimp-dev`, then build with the CMake option:

```bash
sudo apt install g++ libassimp-dev
colcon build --packages-select lookie_description \
  --cmake-args -DLOOKIE_DESCRIPTION_ENABLE_GLB=ON
```

With no converter directory, the build clones `https://github.com/AgilexOpensource/convert_meshes_to_glb.git` (`master`) into the build tree. To use a local checkout instead of cloning:

```bash
colcon build --packages-select lookie_description \
  --cmake-args -DLOOKIE_DESCRIPTION_ENABLE_GLB=ON \
  -DLOOKIE_GLB_CONVERTER_DIR=/path/to/convert_meshes_to_glb
```

Generated files are installed next to the original URDFs and meshes:

```bash
$(ros2 pkg prefix lookie_description)/share/lookie_description/urdf
```

URDF copies are named `<model>_glb.urdf`. The source tree is not modified. `<model>_glb` uses the same initial YAML as `<model>`.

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
| `initial` | empty | Absolute path to an initial YAML; empty uses `config/<model>_initial.yaml` |
| `fixed_frame` | `base_footprint` | RViz Fixed Frame without the namespace, e.g. `odom` |
| `rviz` | `true` | Start RViz; `robot_state_publisher` runs either way |

- `model` names are read from the package's installed `urdf/` directory, so every `urdf/*.urdf` file is a valid choice. Unknown names are rejected.
- A model ending in `_collision` uses the initial configuration of the model without the suffix, and the RViz config [rviz/display_collision.rviz](rviz/display_collision.rviz) instead of [rviz/display.rviz](rviz/display.rviz). A trailing `_glb` is removed before that check, so `<model>_glb` and `<model>_collision_glb` use the same initial YAML and RViz config as the model without `_glb`.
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

## License

Apache-2.0, see [LICENSE](LICENSE) and [NOTICE](NOTICE).
