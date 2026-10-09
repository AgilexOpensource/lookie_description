# robo_description

Full-body URDF models and RViz visualization for ROBO robots, with high/low configurations and different end effectors.

| Model | URDF | Initial joint positions |
|------|------|----------|
| High + Agx gripper | `urdf/robo_high_with_agx_gripper.urdf` | `config/robo_high_with_agx_gripper_initial.yaml` |
| Low + Agx gripper | `urdf/robo_low_with_agx_gripper.urdf` | `config/robo_low_with_agx_gripper_initial.yaml` |
| High + Revo2 hand | `urdf/robo_high_with_revo2_hand.urdf` | `config/robo_high_with_revo2_hand_initial.yaml` |
| Low + Revo2 hand | `urdf/robo_low_with_revo2_hand.urdf` | `config/robo_low_with_revo2_hand_initial.yaml` |

All mesh assets are stored in `urdf/meshes/`.

```
meshes/
├── chassis/
├── head/
├── nero/
├── torsor/
├── end_effector/
│   ├── flange.dae
│   ├── flange.stl
│   ├── agx_gripper/
│   └── revo2/
│       ├── left_hand/
│       └── right_hand/
└── sensors/
    ├── D405/
    ├── fisheye/
    └── mid360s/
```

## Visualization

```bash
colcon build --packages-select robo_description
source install/setup.bash

# High + Agx gripper (default)
ros2 launch robo_description display.launch.py

# Low + Agx gripper
ros2 launch robo_description display.launch.py model:=robo_low_with_agx_gripper

# High + Revo2 hand
ros2 launch robo_description display.launch.py model:=robo_high_with_revo2_hand

# Disable GUI sliders
ros2 launch robo_description display.launch.py gui:=false

# Follow joint feedback from the physical robot
ros2 launch robo_description display.launch.py \
  follow:=true control:=false

# Namespace with GUI sliders (topic resolves to /high/control/joint_states)
ros2 launch robo_description display.launch.py namespace:=high
```

Launch arguments:

| Argument | Default | Description |
|------|------|------|
| `namespace` | Empty | Namespace for nodes and topics; automatically sets the TF `frame_prefix` and RViz Fixed Frame |
| `model` | `robo_high_with_agx_gripper` | Four base models and their `_collision` variants, for eight models in total |
| `gui` | `true` | Enable GUI sliders when `control:=true` |
| `follow` | `false` | When `true`, `robot_state_publisher` subscribes to `feedback_topic` |
| `control` | `true` | When `true`, start `joint_state_publisher` and publish to `control_topic` |
| `control_topic` | `control/joint_states` | Control topic relative to the namespace |
| `feedback_topic` | `feedback/joint_states` | Feedback topic relative to the namespace |

With `namespace:=high`, the default control and feedback topics resolve to `/high/control/joint_states` and `/high/feedback/joint_states`, respectively. The RViz Fixed Frame is `high/chassis_base_link` for all models.

To change the initial joint positions, edit the `zeros` mapping in the corresponding `config/*_initial.yaml` file.

## Collision Models

All four base models include a `_collision.urdf` variant. Append `_collision` to the `model` argument when launching, for example:

```bash
ros2 launch robo_description display.launch.py model:=robo_high_with_agx_gripper_collision
```

Select a `_collision` model to view its collision geometry.

## License

This project is licensed under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE) for the copyright notice.
