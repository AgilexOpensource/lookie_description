# GLB 模型与 display.launch.py

生成 GLB 时，`*_glb.urdf` 会和原来的 URDF 一起装进 `share/lookie_description/urdf`。`launch/display.launch.py` 把该目录下每个 `*.urdf` 都当成可选 `model`。默认模型不变，只有显式选择 `*_glb` 时才会碰到下面的问题。

当前启动文件只认 `_collision`：

- `INITIAL_CONFIG` 用 `removesuffix('_collision')` 决定初始 YAML，再去找 `config/<结果>_initial.yaml`。
- RViz 配置用 `model.endswith('_collision')` 在 `rviz/display.rviz` 和 `rviz/display_collision.rviz` 之间选择。

因此：

| 传入的 model | 会查找的初始 YAML | RViz |
| --- | --- | --- |
| `<model>` | `config/<model>_initial.yaml` | `display.rviz` |
| `<model>_collision` | `config/<model>_initial.yaml` | `display_collision.rviz` |
| `<model>_glb` | `config/<model>_glb_initial.yaml`（不存在，启动失败） | `display.rviz` |
| `<model>_collision_glb` | `config/<model>_collision_glb_initial.yaml`（不存在，启动失败） | `display.rviz` |

转换脚本把后缀加在 `.urdf` 前面，所以碰撞文件现在是 `<model>_collision_glb.urdf`，不以 `_collision` 结尾。

中英文 README 里已经写了“判断前先去掉 `_glb`”。`launch/display.launch.py` 还没有这段逻辑。选定下面一种做法后，README 的 GLB 小节和启动参数里关于 `_glb` 的那一句要改成与做法一致。

`cmake/display.launch copy.py` 是做法三的草稿，不是正在使用的启动文件。

## 做法一：不通过这个 launch 打开 GLB

GLB 的 URDF 和网格仍然安装到 `share/lookie_description/urdf`，给别的程序读取。`display.launch.py` 不改。

默认命令继续使用原来的模型：

```bash
ros2 launch lookie_description display.launch.py
```

传入 `model:=<model>_glb` 或 `model:=<model>_collision_glb` 时，启动会因为找不到初始 YAML 失败。

README 建议改回只说明安装结果，删掉“`<model>_glb` 使用与 `<model>` 相同的初始 YAML”以及“判断前会先去掉末尾的 `_glb`”。

如果希望这两个名字不要出现在 `model` 的可选项里，再改 `launch/display.launch.py` 里扫描模型的那一行：

```python
MODELS = tuple(sorted(
    p.stem
    for p in (get_package_share_path('lookie_description') / 'urdf').glob('*.urdf')
    if not p.stem.endswith('_glb')
))
```

这样 `choices` 里只剩原来的 8 个模型。安装目录中的 `*_glb.urdf` 仍在。

## 做法二：补上配套文件，沿用现有判断

不改 `launch/display.launch.py`。让生成结果满足现有两条规则：碰撞模型以 `_collision` 结尾，初始 YAML 的文件名是去掉该后缀后的名字。

目标文件名：

```text
urdf/<model>_glb.urdf
urdf/<model>_glb_collision.urdf
config/<model>_glb_initial.yaml
```

`<model>_glb_collision` 以 `_collision` 结尾，所以会加载 `display_collision.rviz`，并查找 `config/<model>_glb_initial.yaml`。`<model>_glb` 查找同一个 YAML，并加载 `display.rviz`。

建议改 `cmake/export_glb_urdf.sh`。转换命令成功之后、把临时身份文件移动到 stamp 之前，增加两步。

第一步，把碰撞 URDF 的后缀从末尾的 `_collision_glb` 换成 `_glb_collision`：

```bash
for path in "$OUT"/*_collision_glb.urdf; do
  [ -e "$path" ] || continue
  mv "$path" "${path%_collision_glb.urdf}_glb_collision.urdf"
done
```

第二步，为每个不含 `_collision` 的源 URDF 复制一份初始 YAML。源配置在包的 `config/`，与传给脚本的 `urdf` 目录同级：

```bash
config_src="$(dirname "$SRC_URDF")/config"
config_out="$(dirname "$OUT")/config_glb"
rm -rf "$config_out"
mkdir -p "$config_out"
for path in "$SRC_URDF"/*.urdf; do
  stem="$(basename "$path" .urdf)"
  case "$stem" in
    *_collision) continue ;;
  esac
  cp "$config_src/${stem}_initial.yaml" "$config_out/${stem}_glb_initial.yaml"
done
```

然后在 `cmake/glb_urdf.cmake` 里，现有的 `urdf_glb` 安装规则之外再加：

```cmake
install(
  DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/config_glb/"
  DESTINATION share/${PROJECT_NAME}/config
)
```

`config_glb` 在首次配置时还不存在。与 `urdf_glb` 一样，在 `install()` 前加 `file(MAKE_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/config_glb")`。

stamp 的跳过条件目前查找 `*_glb.urdf`。改名后的 `*_glb_collision.urdf` 和视觉用的 `*_glb.urdf` 仍能匹配。身份文件还要算上 `config/*.yaml`，否则只改初始 YAML 时不会重新复制。把 `export_glb_urdf.sh` 里写入身份的 `find` 从只扫 `urdf` 改为同时扫同级 `config`。

README 建议写明碰撞 GLB 的模型名是 `<model>_glb_collision`，初始 YAML 是 `config/<model>_glb_initial.yaml`。删掉“判断前会先去掉末尾的 `_glb`”。

## 做法三：启动时先去掉 `_glb`

不改生成出来的文件名，也不增加 YAML。`launch/display.launch.py` 在现有判断之前去掉末尾的 `_glb`。

用下面三个函数替换 `INITIAL_CONFIG`：

```python
def _model_without_glb(model: str) -> str:
    return model.removesuffix('_glb')


def _initial_model(model: str) -> str:
    return _model_without_glb(model).removesuffix('_collision')


def _is_collision(model: str) -> bool:
    return _model_without_glb(model).endswith('_collision')
```

`_load_initial_zeros` 里原来的：

```python
path = pkg_path / 'config' / f'{INITIAL_CONFIG[model]}_initial.yaml'
```

改为：

```python
path = pkg_path / 'config' / f'{_initial_model(model)}_initial.yaml'
```

`_setup` 里原来的：

```python
rviz_name = 'display_collision.rviz' if model.endswith('_collision') else 'display.rviz'
```

改为：

```python
rviz_name = 'display_collision.rviz' if _is_collision(model) else 'display.rviz'
```

结果：

| 传入的 model | 初始 YAML | RViz |
| --- | --- | --- |
| `<model>_glb` | `config/<model>_initial.yaml` | `display.rviz` |
| `<model>_collision_glb` | `config/<model>_initial.yaml` | `display_collision.rviz` |

没有 `_glb` 时，`removesuffix('_glb')` 不改变名字，原来的 8 个模型保持原样。

`cmake/display.launch copy.py` 里已经是这三处改动。确认后合并进 `launch/display.launch.py`，然后删除这份草稿。

README 里现有的那句“判断前会先去掉末尾的 `_glb`”与这个做法一致，可以保留。
