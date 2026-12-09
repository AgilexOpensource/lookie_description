# 更新日志

[English](CHANGELOG.md)

本文档记录 `lookie_description` 的版本发布。用法见 [README.zh-CN.md](README.zh-CN.md)，命名规则见 [docs/naming.zh-CN.md](docs/naming.zh-CN.md)。

## 未发布

### 变更

- Trio 躯干立柱加长 3.5 mm：`torso_link4` 上 `head_base_fixed` 0.2085 → 0.212 m，`l_arm_mount` / `r_arm_mount` 0.158 → 0.1615 m。网格和 `torso_link4` 质量特性暂不变，等新 CAD 导出后更新。
- Neo 坐标按 CAD 坐标系表更新：前万向轮舵轮 `(0.2005, ±0.1785, 0.0615)` → `(0.2205, ±0.1785, 0.0585)`（轮子相对舵轮不变），`imu_joint` `(0.199, 0, 0.11641)` → `(0.194, 0, 0.0776)`，`torso_joint1` Z 0.685 → 0.684 m。
- `head_joint1` 限位 -0.5 / 0.9 rad → -20° / +50°（-0.349066 / 0.872665 rad），即新增的结构限位（全部 8 个 URDF）。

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
