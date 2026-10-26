# 修订记录

本文单独记录工程文件、命名规范及启动配置的修订历史。当前使用说明见 [README.md](README.md)，通用命名规则见 [补充说明文件名结构.md](补充说明文件名结构.md)。

## 2026-10-26

### 命名标准落地与文件迁移

- 模型配置统一采用系列、平台（`pf`）、末端执行器（`ee`）三个字段。
- 已确认旧低配 `low` 对应 `lookie_neo`，旧高配 `high` 对应 `lookie_trio`，旧灵巧手 `revo2_hand` 对应 `revo2std`。
- 平台与末端首次登记均从 `r01` 开始。本次为工程命名迁移，不是硬件变更，不增加已登记模块的硬件修订号。
- 重命名 8 个 URDF 和 4 个初始关节配置，同步更新 README、命名规范及 launch 注册项。YAML 仅更新型号说明注释，初始关节值不变。

四种配置主体的新旧名称映射如下：

```text
robo_low_with_agx_gripper  -> lookie__pf-lookie_neo_r01__ee-agx_gripper_r01
robo_high_with_agx_gripper -> lookie__pf-lookie_trio_r01__ee-agx_gripper_r01
robo_low_with_revo2_hand   -> lookie__pf-lookie_neo_r01__ee-revo2std_r01
robo_high_with_revo2_hand  -> lookie__pf-lookie_trio_r01__ee-revo2std_r01
```

普通 URDF、`_collision.urdf` 和 `_initial.yaml` 使用同一配置主体。普通版和碰撞版共享对应的初始关节配置。

Neo + 夹爪和 Trio + 灵巧手仍是初始装配定义；另外两种组合保留为工程已有的模型配置，不因重命名扩大硬件装配支持范围。

### 启动与兼容性

- 默认启动项由高配 + Agx 夹爪改为 Trio + Revo2 Standard 灵巧手：`lookie__pf-lookie_trio_r01__ee-revo2std_r01`。
- 不保留旧文件路径或旧 `model` 参数别名。上述映射仅用于迁移追溯，不是运行时兼容入口；外部调用者必须更新模型名和文件路径。
- 旧模型内容通过 Git 历史追溯；旧名称、未注册修订和未知配置字段明确拒绝，不自动回退到默认模型。
- ROS 包名 `robo_description`、launch 文件名、RViz 配置名、mesh 路径、URDF link/joint 名称及模型几何保持不变。

### 文档组织

将本次迁移记录、新旧名称映射、默认项变更及兼容性决策集中到本文。README 仅说明当前配置和使用方式，命名规范仅定义通用规则，不再内嵌修订历史。
