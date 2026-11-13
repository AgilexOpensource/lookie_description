# lookie_description

URDF models and RViz visualization for the Lookie series, including Neo and Trio platforms with Agx gripper and Revo2 Standard dexterous hand configurations. The ROS package name is `lookie_description`.

## Naming Standard

Official configurations use three fields: series, platform (`pf`), and end effector (`ee`). Platform and end-effector revisions start at `r01` when first registered:

```text
lookie__pf-<platform_model>_r<revision>__ee-<end_effector_model>_r<revision>
```

Fields are separated by double underscores `__`, and each field label is separated from its value by a hyphen `-`. Regular models use `.urdf`, collision visualization variants use `_collision.urdf`, and initial joint configurations use `_initial.yaml`. Hardware revisions are not upgraded automatically; launch options always select a specific configuration.

See [URDF_Filename_Structure.md](URDF_Filename_Structure.md) for the complete naming rules. Revision history is maintained separately in [CHANGELOG.md](CHANGELOG.md).

## Model Configurations

Each of the four configurations provides a regular model and a collision variant, for a total of 8 URDF files:

- **Trio + Revo2 Standard dexterous hand (default)**: platform `lookie_trio_r01`, end effector `revo2std_r01`. Model: [urdf/lookie__pf-lookie_trio_r01__ee-revo2std_r01.urdf](urdf/lookie__pf-lookie_trio_r01__ee-revo2std_r01.urdf); initial configuration: [config/lookie__pf-lookie_trio_r01__ee-revo2std_r01_initial.yaml](config/lookie__pf-lookie_trio_r01__ee-revo2std_r01_initial.yaml).
- **Neo + Agx gripper**: platform `lookie_neo_r01`, end effector `agx_gripper_r01`. Model: [urdf/lookie__pf-lookie_neo_r01__ee-agx_gripper_r01.urdf](urdf/lookie__pf-lookie_neo_r01__ee-agx_gripper_r01.urdf); initial configuration: [config/lookie__pf-lookie_neo_r01__ee-agx_gripper_r01_initial.yaml](config/lookie__pf-lookie_neo_r01__ee-agx_gripper_r01_initial.yaml).
- **Trio + Agx gripper**: platform `lookie_trio_r01`, end effector `agx_gripper_r01`. Model: [urdf/lookie__pf-lookie_trio_r01__ee-agx_gripper_r01.urdf](urdf/lookie__pf-lookie_trio_r01__ee-agx_gripper_r01.urdf); initial configuration: [config/lookie__pf-lookie_trio_r01__ee-agx_gripper_r01_initial.yaml](config/lookie__pf-lookie_trio_r01__ee-agx_gripper_r01_initial.yaml).
- **Neo + Revo2 Standard dexterous hand**: platform `lookie_neo_r01`, end effector `revo2std_r01`. Model: [urdf/lookie__pf-lookie_neo_r01__ee-revo2std_r01.urdf](urdf/lookie__pf-lookie_neo_r01__ee-revo2std_r01.urdf); initial configuration: [config/lookie__pf-lookie_neo_r01__ee-revo2std_r01_initial.yaml](config/lookie__pf-lookie_neo_r01__ee-revo2std_r01_initial.yaml).

Neo + gripper and Trio + dexterous hand define the initial assemblies. Actual hardware assemblies must conform to complete combinations officially verified and released.

All mesh assets are in [urdf/meshes](urdf/meshes), including the chassis, head, arms, torso, end effectors, and sensors.

## Visualization

Build and source the installation environment from the root of your ROS 2 workspace:

```bash
colcon build --packages-select lookie_description
source install/setup.bash

# Trio + Revo2 Standard dexterous hand (default, both revisions are r01)
ros2 launch lookie_description display.launch.py

# Neo + Agx gripper
ros2 launch lookie_description display.launch.py \
  model:=lookie__pf-lookie_neo_r01__ee-agx_gripper_r01

# Trio + Agx gripper
ros2 launch lookie_description display.launch.py \
  model:=lookie__pf-lookie_trio_r01__ee-agx_gripper_r01

# Neo + Revo2 Standard dexterous hand
ros2 launch lookie_description display.launch.py \
  model:=lookie__pf-lookie_neo_r01__ee-revo2std_r01

# Disable GUI sliders
ros2 launch lookie_description display.launch.py gui:=false

# Follow joint feedback from the physical robot
ros2 launch lookie_description display.launch.py \
  follow:=true control:=false

# Use a namespace (control topic: /trio/control/joint_states)
ros2 launch lookie_description display.launch.py namespace:=trio
```

Launch arguments:

- `namespace`: empty by default. Sets the namespace for nodes and topics, and automatically adjusts the TF `frame_prefix` and RViz Fixed Frame.
- `model`: defaults to `lookie__pf-lookie_trio_r01__ee-revo2std_r01`. Accepts only the four configuration stems above and their `_collision` variants, without a file extension.
- `gui`: defaults to `true`. Enables joint GUI sliders when `control:=true`.
- `follow`: defaults to `false`. When `true`, `robot_state_publisher` subscribes to `feedback_topic`.
- `control`: defaults to `true`. Starts `joint_state_publisher` and publishes joint states to `control_topic`.
- `control_topic`: defaults to `control/joint_states`, relative to the namespace.
- `feedback_topic`: defaults to `feedback/joint_states`, relative to the namespace.
- `fixed_frame`: defaults to `base_footprint`. RViz Fixed Frame without the namespace, e.g. `odom`.
- `rviz`: defaults to `true`. `false` skips RViz; `robot_state_publisher` still runs.
- `initial`: empty by default. Absolute path to an initial YAML with a `zeros` mapping; empty selects `config/<model>_initial.yaml`.

With `control:=true`, sliders start at the `initial` pose and publish immediately. On a physical robot this commands every joint to that pose as soon as the driver accepts commands.

With `namespace:=trio`, the default topics are `/trio/control/joint_states` and `/trio/feedback/joint_states`, and the RViz Fixed Frame is `trio/base_footprint`. The namespace is customizable and does not select the model.

To adjust initial joint positions, edit the `zeros` mapping in the corresponding initial configuration. Regular and collision variants share initial values for the same configuration stem.

## Collision Models

Append `_collision` to the configuration stem in `model`, for example:

```bash
ros2 launch lookie_description display.launch.py \
  model:=lookie__pf-lookie_trio_r01__ee-revo2std_r01_collision
```

Collision visualization variants load [rviz/display_collision.rviz](rviz/display_collision.rviz); regular variants load [rviz/display.rviz](rviz/display.rviz). The absence of the `_collision` suffix does not mean that a regular URDF contains no collision geometry.

## License

This project is licensed under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE) for copyright notices.
