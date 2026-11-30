# lookie_description

[English](README.md)

Lookie Trio 与 Neo 机器人的 URDF 模型、网格和 RViz 可视化，供需要在 ROS 2 中使用机器人描述的开发者使用。

## 环境要求

已在 Ubuntu 22.04 + ROS 2 Humble 上测试。

## 安装

```bash
mkdir -p ~/lookie_ws/src && cd ~/lookie_ws/src
git clone https://github.com/AgilexOpensource/lookie_description.git
cd ~/lookie_ws
source /opt/ros/humble/setup.bash
rosdep install --from-paths src --ignore-src -y
colcon build --packages-select lookie_description
source install/setup.bash
```

## 使用

在 RViz 中显示默认模型（Trio + Revo2 Standard 灵巧手），并带关节滑块：

```bash
ros2 launch lookie_description display.launch.py
```

更多示例：

```bash
# Neo + Agx 夹爪
ros2 launch lookie_description display.launch.py \
  model:=lookie__pf-lookie_neo_r01__ee-agx_gripper_r01

# 碰撞几何，加载 rviz/display_collision.rviz
ros2 launch lookie_description display.launch.py \
  model:=lookie__pf-lookie_trio_r01__ee-revo2std_r01_collision

# 跟随运行中机器人的关节反馈，不启动滑块
ros2 launch lookie_description display.launch.py follow:=true control:=false

# 命名空间：话题 /trio/control/joint_states，Fixed Frame 为 trio/base_footprint
ros2 launch lookie_description display.launch.py namespace:=trio
```

### 启动参数

| 参数 | 默认值 | 说明 |
| --- | --- | --- |
| `model` | `lookie__pf-lookie_trio_r01__ee-revo2std_r01` | 任一 `urdf/<model>.urdf` 的文件名 |
| `namespace` | 空 | 节点、话题及 TF `frame_prefix` 的命名空间 |
| `gui` | `true` | `control:=true` 时使用 `joint_state_publisher_gui` 滑块 |
| `control` | `true` | 在 `control_topic` 上启动关节状态发布 |
| `follow` | `false` | `robot_state_publisher` 改读 `feedback_topic` 而非 `control_topic` |
| `control_topic` | `control/joint_states` | 发布的关节状态，相对命名空间 |
| `feedback_topic` | `feedback/joint_states` | `follow:=true` 时使用的关节反馈 |
| `initial` | 空 | 初始 YAML 的绝对路径；为空时使用匹配的 `config/<头部>_initial.yaml` |
| `fixed_frame` | `base_footprint` | 不含命名空间的 RViz Fixed Frame，例如 `odom` |
| `rviz` | `true` | 启动 RViz；`robot_state_publisher` 始终运行 |

- `model` 的可选值读取自本包安装后的 `urdf/` 目录，任一 `urdf/*.urdf` 文件都是合法取值，未知名称会被拒绝。
- 初始 YAML 按头部匹配：`config/<头部>_initial.yaml` 的 `<头部>` 等于模型名，或是模型名开头且后面紧跟 `_`。因此 `<model>_collision` 及其他以 `_` 加后缀的变体都使用 `<model>` 的初始 YAML。必须正好匹配一个 YAML；没有匹配，或多个同时匹配（名称过短或未按规则命名）时，launch 打印警告并使用默认的全零位姿。
- 模型名中含 `_collision` 段时加载 RViz 配置 [rviz/display_collision.rviz](rviz/display_collision.rviz)，而非 [rviz/display.rviz](rviz/display.rviz)。
- 初始 YAML 顶层为 `zeros` 映射（关节名到位置），URDF 中不存在的关节会被忽略。滑块从该位姿开始。
- 设置 `namespace` 后，RViz Fixed Frame 为 `<namespace>/<fixed_frame>`。命名空间不决定模型。

> **安全：** `control:=true` 时滑块会立即在 `control_topic` 上发布初始位姿。若有机器人驱动订阅该话题，驱动一旦接受指令，所有关节都会运动到该位姿。仅可视化运行中的机器人时请使用 `control:=false`。

## 模型与命名

| 模型 | 平台 | 末端执行器 |
| --- | --- | --- |
| `lookie__pf-lookie_trio_r01__ee-revo2std_r01` | Trio r01 | Revo2 Standard 灵巧手 r01 |
| `lookie__pf-lookie_trio_r01__ee-agx_gripper_r01` | Trio r01 | Agx 夹爪 r01 |
| `lookie__pf-lookie_neo_r01__ee-agx_gripper_r01` | Neo r01 | Agx 夹爪 r01 |
| `lookie__pf-lookie_neo_r01__ee-revo2std_r01` | Neo r01 | Revo2 Standard 灵巧手 r01 |

每个模型有三个配套文件：

```text
urdf/<model>.urdf
urdf/<model>_collision.urdf
config/<model>_initial.yaml
```

名称格式为 `lookie__pf-<平台>_r<修订>__ee-<末端>_r<修订>`。新增模型时添加这三个文件并重新编译本包，`display.launch.py` 无需改代码即可识别。完整命名与修订规则见 [docs/naming.zh-CN.md](docs/naming.zh-CN.md)，版本记录见 [CHANGELOG.zh-CN.md](CHANGELOG.zh-CN.md)。网格位于 [urdf/meshes](urdf/meshes)。

## 编译时生成器

编译时生成器是可选插件，本包不写死任何一个：`package.xml` 声明 `<group_depend>robot_description_generators</group_depend>`，`CMakeLists.txt` 加载所有注册了 ament 资源 `robot_description_generators` 的已安装包，并执行它们向同名 ament 扩展点注册的扩展。工作空间里有这类包时 colcon 先编译它们；rosdep 不会要求安装。之后新加入的生成器，下一次编译即自动执行。

## 测试

```bash
colcon test --packages-select lookie_description
colcon test-result --verbose
```

除 ament 代码检查外，[test/test_models.py](test/test_models.py) 检查每个 URDF 引用的网格文件和关节连杆都存在、每个模型都能找到初始 YAML，且 YAML 中只包含该 URDF 的关节。

## 许可证

Apache-2.0，见 [LICENSE](LICENSE) 和 [NOTICE](NOTICE)。
