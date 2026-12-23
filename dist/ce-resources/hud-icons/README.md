# HUD Icons & Panels for CraftEngine

按用户提供的 HUD 截图重绘的 CraftEngine 图像资源包：金色时钟、银色定位徽章、白色云朵（雨天）、**整块预渲染的圆角面板**，以及给 `InfoHud` 插件用的全透明 PINK BossBar 贴图。适用于 **Minecraft 26.3 / 26.4 / 26.4.1**（Paper/Purpur）上的 CraftEngine。

**2.5.1 修复**：2.5.0 的全透明面板 PNG 在原版客户端里 advance 只有 1px（见下文「字形 advance」），导致三块面板文字/图标全部重叠。现在每张面板与图标贴图都带一个不可见的 `alpha=1` 哨兵像素，使面板 advance = 宽度 + 1、图标 advance = 17，需与 `InfoHud 1.3.1-26.4`（或更新）配套使用。

## 目录结构

```
hud-icons/
├── pack.yml                         # CE 包声明（namespace: hud，version 2.5.1）
├── configuration/
│   ├── hud_icons.yml                # 三个图标
│   └── panels.yml                   # 181 个整块面板字形（40..400px，每 2px）
└── resourcepack/
    └── assets/
        ├── hud/
        │   ├── textures/font/hud/
        │   │   ├── clock.png        # 16×16
        │   │   ├── location.png     # 16×16
        │   │   ├── weather.png      # 16×16
        │   │   └── panel/
        │   │       └── panel_040.png .. panel_400.png   # 每张就是一块完整面板
        │   └── font/
        │       └── spaces.json      # -32..+32 间距字体
        └── minecraft/textures/gui/sprites/boss_bar/
            ├── pink_background.png  # 182×5 全透明
            └── pink_progress.png    # 182×5 全透明
```

> CE 会自动生成合并资源包的 `pack.mcmeta`，这里的 `resourcepack/` 内**不要**再放 `pack.mcmeta`，否则会和 CE 生成的冲突。

## 安装

1. 把 `hud-icons` 整个文件夹复制到服务器的 `plugins/CraftEngine/resources/`。
2. 执行 `/ce reload all`。
3. 用 `/ce debug image hud:clock` 验证图标是否加载。

## 图标

| ID | 尺寸 | 用途 | MiniMessage |
|----|------|------|-------------|
| `hud:clock` | 16×16 | 金色时钟 | `<image:hud:clock>` |
| `hud:location` | 16×16 | 银色定位徽章（红色标记条） | `<image:hud:location>` |
| `hud:weather_rain` | 16×16 | 白色云朵（雨天） | `<image:hud:weather_rain>` |

图标 `height: 16, ascent: 11`，垂直中心与 9px 原版文字对齐。

## 整块面板（不再用 2px 中段拼接）

之前把面板拆成 `left + mid×N + right`，在 26.3 上中段的 1px advance 误差会被放大几百次，表现为面板被拉宽、出现竖条纹、内容偏移。现在改为：

- **每个宽度一张完整面板图**：`panel_040.png` 到 `panel_400.png`，步长 2px；
- 每张图对应一个字形，字符从 `\uE200`（40px）到 `\uE2B4`（400px），`height: 16, ascent: 11`；
- 插件按文字估算宽度选一个字形，**完全不拼接**，advance 就是整块面板宽度；
- 面板样式：**2.5.0 起全透明**（原 60% 黑底圆角已按需求移除，只剩布局占位），16px 高，从屏幕顶部 `y=0` 开始，文字在 `y=3..11`。

`configuration/panels.yml` 由 `tools/generate_panels_config.py` 生成，**不要手工改 char 顺序**，否则插件对不上。

## 字形 advance（2.5.1 修复，必读）

原版客户端的 bitmap 字体 provider（26.3 / 26.4 / 26.4.1 客户端 `BitmapProvider$Definition` 已核对）按**最右侧非零像素列**计算字形 advance：

```text
advance = floor(0.5 + rightmostNonZeroColumn * scale) + 1
```

所以 PNG 有多宽不重要，重要的是最右一列有没有像素：

- 2.5.0 的面板全透明（`actualWidth = 0`）→ 客户端只前进 **1px**，而插件用负间距回退 W，三块面板全部叠在一起（就是 2.5.0 在实际游戏里显示错乱的原因）；
- 图标四周有透明边（最右可见列 11/12）→ advance 只有 13/14px，不是 16px。

2.5.1 的修正：

- 每张面板 PNG 在**最后一列**保留一个 `(255,255,255,1)` 哨兵像素（alpha 1/255，肉眼不可见）→ 面板 advance = `width + 1`；
- 三个图标同样在 `(15,15)` 加哨兵像素 → 图标 advance = 17px；
- 插件侧用 `-(width + 1)` 精确回退、图标按 17px 计算，`Widths` 估算误差只影响尾部前向间距，不再导致面板重叠。

`tools/build_pack.py` 会按上面的公式检查全部 181 张面板与 3 个图标的 advance，不匹配直接失败。**不要清理这些哨兵像素**，否则 HUD 会再次错位。

## 透明 PINK BossBar

`assets/minecraft/textures/gui/sprites/boss_bar/pink_background.png` 与 `pink_progress.png` 是 182×5 全透明贴图。`InfoHud` 用 Adventure BossBar（颜色 `PINK`）承载 HUD，所以屏幕上只看见文字与面板，没有原版血条。

- 其他插件如果也用 `PINK` BossBar，它们的条会一起消失；不要让别的插件用 PINK，或改 `bar-color` 并为新颜色补透明贴图。
- 不用 `InfoHud` 时可以删掉 `assets/minecraft/textures/gui/sprites/boss_bar/`。

## 配套 InfoHud 插件

`InfoHud/26.4/dist/InfoHud-1.3.1-26.4.jar`：

```text
/ih reload    重载配置（op）
/ih toggle    隐藏/显示自己的 HUD
/ih preview   立即刷新一次
```

插件只用 `hud:hud` / `hud:spaces` 字体字符，不调用 CraftEngine API；资源包由 CE 正常下发即可。

## 26.3 / 26.4 / 26.4.1 说明

- 资源包格式由 CraftEngine 按服务端版本生成，本包不含 `pack.mcmeta`，不绑定 `pack_format` 数字。
- 贴图 1:1 像素画，无平滑缩放。
- 需要 CE 版本本身支持对应服务端版本（26.3 / 26.4 / 26.4.1）；包内配置没有版本选择器（26.4.1 与 26.3/26.4 的资源包格式差异由 CE 生成的 `pack.mcmeta` 处理，本包不含该文件）。

## 限制

**资源包本身不会画 HUD。** CE 只把 `<image:...>` 变成字形；三块面板要由 `InfoHud` 插件拼出来并定时刷新。不装插件时，只会在聊天/标题里看到图标和面板字形。

## 重新生成

```powershell
python tools/extract_icons.py          # 从 reference/hud.png 还原三个图标（含 advance 哨兵）
python tools/generate_assets.py         # 生成 181 张整块面板（含 advance 哨兵）
python tools/generate_panels_config.py  # 生成 configuration/panels.yml
python tools/make_preview.py            # 生成 preview/ 预览
python tools/build_pack.py              # 校验 advance 并重建 dist 自托管文件夹与 zip
```

图标从 `reference/hud.png` 按 1:1 像素提取，不重建描边（2026-12-14 起去掉外圈黑边，只保留原图可见像素）；面板由脚本绘制。依赖 Pillow，`extract_icons.py` 额外依赖 NumPy 与 SciPy。
