# 更新日志

[English](CHANGELOG.md)

本文档记录 `lookie_description` 的版本发布。用法见 [README.zh-CN.md](README.zh-CN.md)，命名规则见 [docs/naming.zh-CN.md](docs/naming.zh-CN.md)。

## 0.5.0 - 2026-12-17

### 变更

- 减小模型体积。
- Neo `torso_joint2`（腰部俯仰）限位：±75° → ±90°。
- 机械臂安装高度下调：Neo ±0.0665 → ±0.0625 m（4 mm），Trio ±0.1615 → ±0.159 m（2.5 mm）。

## 0.4.0 - 2026-12-15

### 变更

- Trio `imu_link` 显示底盘 IMU 网格 `sensors/imu/imu`，与 Neo 同一零件，不再是 1 cm 方块。
- 按 2026-12-15 的 CAD 质量属性补上质量特性：`fisheye_link`、手部相机、夹爪相机支架和夹爪相机。
- `livox_frame` 质量 265 g。CAD 惯量无效，质心和惯量按网格计算。
- Neo `chassis_base_link`：58.90 kg，质心 (-36.7, 0.3, 77.2) mm，惯量 2.07 / 1.79 / 3.44 kg·m²。CAD 底盘里含雷达及其无效惯量，雷达是单独的连杆，已从底盘中扣除。
- `D405_link` 质量用 CAD 的 10.2 g。CAD 坐标系与网格不一致，质心和惯量按网格计算。
- 没有 CAD 质量数据的零件按网格估算：底盘 `imu_link`（10.7 g）和相机插头（9.9 g），密度取 1.4 g/cm³，即 CAD 手部相机、D405、鱼眼的平均密度。
- Trio `torso_link4` 网格更新，质量特性不变。
- 碰撞版 URDF 把底盘总成简化为 `chassis_base_link` 上的一个几何体，包住底盘、轮子、雷达和 IMU：Neo 为 0.677 × 0.6186 × 0.2578 m 的长方体，Trio 为半径 0.3454 m、高 0.2802 m 的圆柱。轮子、`livox_frame` 和 `imu_link` 不再带碰撞几何，相关碰撞对随之去掉。

### 新增

- 新增胸部相机 `chest_camera_link`（D405 网格）：Neo 挂在 `torso_link2` 的 (0.108, -0.3005, 0.009) m，Trio 挂在 `torso_link4` 的 (0.10713, 0.00901, 0.14052) m，零位时坐标轴与世界系平行。
- 新增头部 IMU `head_imu_link`，挂在 `head_link2` 的 (0.043, 0, 0.092) m，坐标轴与 `head_link2` 一致，带 CAD 质量特性，无网格。
- 新增相机插头 `l/r_hand_camera_plug_link`、`l/r_gripper_camera_plug_link`（网格 `sensors/hand_camera/camera_plug`），挂在各末端相机下，位置 (12.5, -2.75, -13.74) mm，绕 x、z 各转 180°。

## 0.3.0 - 2026-12-15

### 变更

网格，来自 2026-12-14 的 CAD 导出（DAE 显示，STL 碰撞）：

- Neo 底盘、升降腰部、头部、MID-360S、鱼眼和 D405。
- Neo `imu_link` 显示底盘 IMU 网格 `sensors/imu/imu`，不再是 1 cm 方块。
- Neo 轮子每种零件一个网格：两个驱动轮共用 `chassis/diff/drive_wheel_link`，三个万向轮共用 `caster_wheel_base_link` 和 `caster_wheel_link`，删除各轮单独的网格。
- Revo2 手部法兰 `flange1` 去掉原来的相机环，显示改用 DAE。
- Trio `torso_link1` 和 `torso_link2` 不再出现黑灰碎块，几何不变。
- 质量特性按 CAD 质量属性更新（含惯性积）：Neo `torso_base_link`、`torso_link1`、`torso_link2` 和三个万向轮舵轮，全部模型的头部三个连杆，Revo2 模型的 `l/r_flange1`。Neo `chassis_base_link` 随底盘减重从 67.98 kg 改为 59.44 kg，质心用 CAD 值；CAD 惯量偏大约两个数量级，因此惯量按质量比例缩放。

碰撞：

- Trio 碰撞版 URDF：底盘圆柱半径 0.332481 → 0.334481 m，三个轮子圆柱半径 0.103015 → 0.105015 m，完整包住网格。

坐标：

- Neo 按 CAD 坐标系表：前万向轮舵轮 `(0.2005, ±0.1785, 0.0615)` → `(0.2205, ±0.1785, 0.0585)`，后万向轮舵轮 Z 0.0615 → 0.06135 m，`imu_joint` `(0.199, 0, 0.11641)` → `(0.194, 0, 0.0776)`，`torso_joint1` Z 0.685 → 0.684 m。
- Trio 躯干立柱加长 3.5 mm：`head_base_fixed` 0.2085 → 0.212 m，`l_arm_mount` / `r_arm_mount` 0.158 → 0.1615 m。`torso_link4` 的网格和质量特性不变。

关节限位：

- `head_joint1`：-0.5 / 0.9 rad → -20° / +50°，即新的结构限位（全部模型）。
- Neo `torso_joint2`（腰部俯仰）：±1.55225 rad → ±75°。

### 新增

- 末端相机，均为固定连杆。灵巧手相机支架带 CAD 质量特性，夹爪支架和相机暂无。相机统一使用网格 `sensors/hand_camera/hand_camera`。

  | 模型 | 支架连杆（父连杆） | 相机连杆 | 支架网格（`end_effector/camera_stand/`） |
  |---|---|---|---|
  | Revo2 | `l/r_hand_camera_stand_link`（`l/r_flange1`） | `l/r_hand_camera_link` | `left_hand_camera_stand`、`right_hand_camera_stand` |
  | AGX 夹爪 | `l/r_gripper_camera_stand_link`（`l/r_gripper_base_link`） | `l/r_gripper_camera_link` | `gripper_camera_stand` |

  位姿来自 CAD 坐标系表，并已在 RViz 中对照安装孔位确认。

## 0.2.0 - 2026-12-03

### 变更

- `display.launch.py` 按头部匹配选择初始 YAML：`config/<头部>_initial.yaml` 的 `<头部>` 等于模型名或是模型名开头且后接 `_`；不是正好一个匹配时打印警告并使用全零位姿。其他以 `_` 加后缀的变体无需改 launch 即可使用。模型名任意位置含 `_collision` 段时使用 `display_collision.rviz`。
- Neo `torso_joint1`（升降柱）上限 0.4 → 0.395 m，即升降柱实际能到的最高位置；速度上限 0.01 → 0.015 m/s。
- Trio 躯干网格与惯量随新的 4 自由度折叠腿 CAD 更新：`torso_base_link`、`torso_link1`、`torso_link2`、`torso_link3` 的几何及质量、质心、惯量张量，`torso_joint2` 原点 0.400 → 0.345 m，`torso_joint3` 原点 0.330 → 0.385 m。两段长度之和仍为 0.730 m，胸部高度不变。
- Trio 初始腰部角度 `-0.688 / 1.219 / -0.531` → `-0.791 / 1.215 / -0.424`，`chest_link` 位姿保持不变：X ≈ 0，Z 在 `chassis_base_link` 上方 1.000 m（两个 Trio 初始 YAML）。

### 新增

- 通过包组和扩展点 `robot_description_generators` 支持可选的编译时生成器，不写死具体包。
- `test/test_models.py` 检查每个模型的网格文件、关节连杆和初始 YAML；`colcon test` 全部代码检查通过。
- Revo2 灵巧手 URDF 增加掌心 `l_palm` / `r_palm`（固定连杆），在 `left/right_base_link` Z 向 +0.07 m（指根在 0.08 m），作为遥操作中臂末端的映射点。
- 所有 URDF 增加根连杆 `base_footprint`（REP-105），即 `chassis_base_link` 正下方的地面点，通过固定关节 `base_footprint_joint` 连接（Trio Z 向 +0.19795 m，Neo Z 向 +0.035 m）。
- `display.launch.py` 增加参数 `fixed_frame`（默认 `base_footprint`）和 `rviz`（默认 `true`）。
- 所有 URDF 增加参考坐标系 `chest_link`，带红色标记球，通过固定关节 `chest_fixed` 连接到 `torso_link4`（Trio，Z 向 +0.108 m）或 `torso_link2`（Neo）。

## 0.1.0 - 2026-10-26

### 首次发布

- 面向 Lookie Neo 与 Trio 平台的 ROS 2 描述包，包含 Agx 夹爪和 Revo2 标准版灵巧手两种末端配置。
- 八个 URDF 文件，覆盖四种机型配置，每种配置有常规和碰撞可视化两个版本；另有四份共用的初始关节配置和网格资源。
- 配置文件名标明系列、平台（`pf`）和末端执行器（`ee`），平台与末端执行器的初始硬件修订为 `r01`。
- 通过 `display.launch.py` 在 RViz 中可视化，默认机型为 Trio + Revo2 标准版灵巧手：`lookie__pf-lookie_trio_r01__ee-revo2std_r01`。
- 启动选项支持选择机型、命名空间、关节 GUI 控制、真机反馈，以及可配置的控制和反馈话题。
- 英文使用文档，以及中英双语的 URDF 文件名规范。
