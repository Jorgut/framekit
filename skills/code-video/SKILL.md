---
name: code-video
description: 代码视频三引擎分工与确定性渲染。HyperFrames 主候选、Remotion 备选、Pillow 绘画型；环境固化配置、许可标注与版本锁定，渲染结果可复现可核查。
---

# code-video — 代码视频引擎与确定性渲染

## 输入 / 输出契约

- 输入：已确认的脚本/分镜、版式与字幕数据、目标规格（尺寸/帧率/时长）。
- 输出：可复现的工程文件（HTML 或 React 或 Python）+ 成片 MP4 + ffprobe 与抽帧证据。引擎与版本在 `video-router` 判轨时锁定。

## 三引擎分工

| 引擎 | 适用 | 许可 | 状态 |
|---|---|---|---|
| HyperFrames | HTML 原生排版/字幕/名牌/数据动效，单 index.html 交接 | Apache-2.0 | 主候选，2026-12-30 隔离试用通过，待定版 |
| Remotion | React 组件复用、生态镜头卡、云渲染需求 | 两级许可（个人/≤3 人免费商用，非标准开源） | 备选/对照，隔离试用通过 |
| Pillow 逐帧 | 绘画型、逐帧绘制、封面与字幕脚本 | 自有脚本 | 现行管线 |

自有薄引擎（HTML 逐帧 seek + 截图 + ffmpeg）为待定提案，未做原型验证、未定版，不作默认引擎。

2026-12-30 同题隔离试用（6s / 1920×1080 / 30fps）：两引擎成片规格均核实无误、抽帧目检通过、重渲 md5 逐位一致；HyperFrames 编写单文件约 3 分钟、渲染约 19s、node_modules 约 149MB；Remotion 编写 3 文件约 2 分钟、二次渲染 19.7s、node_modules 约 757MB。详见 `../../docs/research-2026-12-30.md`。

## HyperFrames 环境固化（试用踩坑，照此配置）

- 锁精确版本（试用版 hyperframes 0.10.81、gsap 3.15.0），升级先看 diff；迭代快，不跟浮动版。
- 脚手架必须加 `--skip-skills`，否则默认往 agent 目录装 skills。
- 无系统 Chrome 环境：显式设浏览器路径（如本机已有的 chrome-headless-shell）并关 sandbox（`HYPERFRAMES_BROWSER_PATH` + `HYPERFRAMES_CHROME_SANDBOX=0`），否则默认启动失败。
- 缓存显式收回工程内（`HYPERFRAMES_CACHE_DIR=$PWD/.hf-cache`），默认会写 home 目录；临时目录空间不足时 TMPDIR 指到工程内。
- 模板 GSAP 走 CDN 与离线确定性矛盾：本地 vendor 化引用，不依赖网络。
- HeyGen 云端路径（Studio/credits/share 登录）不进自动流程；只用本地零 key CLI，付费与登录停等用户确认。

## Remotion 许可标注

- 个人 / ≤3 名员工营利组织 / 非营利免费商用；禁止复制改源码卖衍生品；5.0 许可小改动待核。工程与文档中标注此边界，不暗示开源。
- 官方 skills 仓无 LICENSE：只引用链接不复制文本；其中 license 技能的购买引导隔离、人工确认。
- 锁精确版本（试用版 remotion 4.0.552、react 19.3.1）；字体内嵌或锁定，不靠系统字体栈漂移。

## Pillow 绘画型

- 逐帧绘制 + ffmpeg 编码，适合绘画/图形逐帧生长类画面；封面 `../../scripts/cover.py`、字幕 `../../scripts/subtitle.py` 沿用现有标准。
- 帧为纯函数：同一输入同一输出，禁随机与时钟依赖。

## 确定性渲染（全引擎）

- 禁随机数、当前时间、网络请求进入画面计算；动画由帧号/时间参数纯函数驱动。
- 依赖锁精确版本，字体锁定，素材路径相对工程。
- 交付附确定性证据：同输入重渲 md5 一致，或抽帧哈希一致；ffprobe 核实尺寸/帧率/时长/音轨。

## 确认门与 QA

- 引擎锁定、付费渲染/云渲染停等用户；只在确认单已批时渲染。
- 成片过 `../shot-qa/SKILL.md`：抽帧查溢出/乱码/字幕胶囊（已批无字幕母版查无残留），1× 带声音审片，技术检查与验收分开记录。
