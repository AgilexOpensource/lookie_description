# robo_description

Lookie 系列整机 URDF 模型与 RViz 可视化，包含 Neo、Trio 平台及 Agx 夹爪、Revo2 Standard 灵巧手配置。ROS 包名为 `robo_description`。

## 命名标准

正式配置使用系列、平台（`pf`）、末端执行器（`ee`）三个字段，首次登记的平台和末端修订均从 `r01` 开始：

```text
lookie__pf-<平台型号>_r<修订号>__ee-<末端型号>_r<修订号>
```

字段间用双下划线 `__`，字段标签与值之间用连字符 `-`。普通模型使用 `.urdf`，碰撞展示版使用 `_collision.urdf`，初始关节配置使用 `_initial.yaml`。硬件修订不会自动升级，启动项始终指向确定的配置。

完整命名规则见 [补充说明文件名结构.md](补充说明文件名结构.md)。修订记录单独维护于 [CHANGELOG.md](CHANGELOG.md)。

## 模型配置

四种配置各提供普通版和碰撞版，共 8 个 URDF：

- **Trio + Revo2 Standard 灵巧手（默认）**：平台 `lookie_trio_r01`，末端 `revo2std_r01`。模型：[urdf/lookie__pf-lookie_trio_r01__ee-revo2std_r01.urdf](urdf/lookie__pf-lookie_trio_r01__ee-revo2std_r01.urdf)；初始配置：[config/lookie__pf-lookie_trio_r01__ee-revo2std_r01_initial.yaml](config/lookie__pf-lookie_trio_r01__ee-revo2std_r01_initial.yaml)。
- **Neo + Agx 夹爪**：平台 `lookie_neo_r01`，末端 `agx_gripper_r01`。模型：[urdf/lookie__pf-lookie_neo_r01__ee-agx_gripper_r01.urdf](urdf/lookie__pf-lookie_neo_r01__ee-agx_gripper_r01.urdf)；初始配置：[config/lookie__pf-lookie_neo_r01__ee-agx_gripper_r01_initial.yaml](config/lookie__pf-lookie_neo_r01__ee-agx_gripper_r01_initial.yaml)。
- **Trio + Agx 夹爪**：平台 `lookie_trio_r01`，末端 `agx_gripper_r01`。模型：[urdf/lookie__pf-lookie_trio_r01__ee-agx_gripper_r01.urdf](urdf/lookie__pf-lookie_trio_r01__ee-agx_gripper_r01.urdf)；初始配置：[config/lookie__pf-lookie_trio_r01__ee-agx_gripper_r01_initial.yaml](config/lookie__pf-lookie_trio_r01__ee-agx_gripper_r01_initial.yaml)。
- **Neo + Revo2 Standard 灵巧手**：平台 `lookie_neo_r01`，末端 `revo2std_r01`。模型：[urdf/lookie__pf-lookie_neo_r01__ee-revo2std_r01.urdf](urdf/lookie__pf-lookie_neo_r01__ee-revo2std_r01.urdf)；初始配置：[config/lookie__pf-lookie_neo_r01__ee-revo2std_r01_initial.yaml](config/lookie__pf-lookie_neo_r01__ee-revo2std_r01_initial.yaml)。

Neo + 夹爪和 Trio + 灵巧手为初始装配定义。实际硬件装配应以官方验证及发布的完整组合为准。

所有 mesh 资源位于 [urdf/meshes](urdf/meshes)，包括底盘、头部、机械臂、躯干、末端执行器和传感器。

## 可视化

在 ROS 2 工作区根目录构建并加载安装环境：

```bash
colcon build --packages-select robo_description
source install/setup.bash

# Trio + Revo2 Standard 灵巧手（默认，平台和末端均为 r01）
ros2 launch robo_description display.launch.py

# Neo + Agx 夹爪
ros2 launch robo_description display.launch.py \
  model:=lookie__pf-lookie_neo_r01__ee-agx_gripper_r01

# Trio + Agx 夹爪
ros2 launch robo_description display.launch.py \
  model:=lookie__pf-lookie_trio_r01__ee-agx_gripper_r01

# Neo + Revo2 Standard 灵巧手
ros2 launch robo_description display.launch.py \
  model:=lookie__pf-lookie_neo_r01__ee-revo2std_r01

# 关闭 GUI 滑块
ros2 launch robo_description display.launch.py gui:=false

# 跟随实体机器人的关节反馈
ros2 launch robo_description display.launch.py \
  follow:=true control:=false

# 使用命名空间（控制话题为 /trio/control/joint_states）
ros2 launch robo_description display.launch.py namespace:=trio
```

启动参数：

- `namespace`：默认空，为节点和话题设置命名空间，并自动调整 TF 的 `frame_prefix` 及 RViz Fixed Frame。
- `model`：默认 `lookie__pf-lookie_trio_r01__ee-revo2std_r01`，仅接受上述四种配置主体及其 `_collision` 变体，不包含扩展名。
- `gui`：默认 `true`，在 `control:=true` 时启用关节 GUI 滑块。
- `follow`：默认 `false`，为 `true` 时 `robot_state_publisher` 订阅 `feedback_topic`。
- `control`：默认 `true`，启动 `joint_state_publisher` 并向 `control_topic` 发布关节状态。
- `control_topic`：默认 `control/joint_states`，相对于命名空间的控制话题。
- `feedback_topic`：默认 `feedback/joint_states`，相对于命名空间的反馈话题。

使用 `namespace:=trio` 时，默认话题为 `/trio/control/joint_states` 和 `/trio/feedback/joint_states`，RViz Fixed Frame 为 `trio/chassis_base_link`。命名空间可自定义，不是型号选择参数。

调整初始关节位置时，修改对应初始配置的 `zeros` 映射。普通版和碰撞版共享同一配置主体的初始值。

## 碰撞模型

在 `model` 的配置主体后添加 `_collision`，例如：

```bash
ros2 launch robo_description display.launch.py \
  model:=lookie__pf-lookie_trio_r01__ee-revo2std_r01_collision
```

碰撞展示版加载 [rviz/display_collision.rviz](rviz/display_collision.rviz)，普通版加载 [rviz/display.rviz](rviz/display.rviz)。普通 URDF 没有 `_collision` 后缀不表示其不含碰撞几何。

## 许可证

本工程采用 [Apache License 2.0](LICENSE)，版权说明见 [NOTICE](NOTICE)。
