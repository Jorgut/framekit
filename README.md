<h1 align="center">
  <img src="docs/brand/framekit.svg" width="640" alt="FrameKit" />
</h1>

<p align="center">
  <a href="README.en.md">English</a> ·
  <a href="docs/brand/iris.html">Iris 互动版</a>（下载 HTML 后用浏览器打开）
</p>

[![GitHub stars](https://img.shields.io/github/stars/Jorgut/framekit?style=flat-square&color=FF4D00)](https://github.com/Jorgut/framekit/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/Jorgut/framekit?style=flat-square&color=0A0A0A)](https://github.com/Jorgut/framekit/commits/main)
[![Skills](https://img.shields.io/badge/skills-7-FF4D00?style=flat-square)](skills/video-router/SKILL.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-FF4D00?style=flat-square)](LICENSE)
[![Engines](https://img.shields.io/badge/engines-HyperFrames%20%7C%20Remotion%20%7C%20PIL-0A0A0A?style=flat-square)](skills/code-video/SKILL.md)

**Works with**

![Claude Code](https://img.shields.io/badge/Claude_Code-0A0A0A?style=flat-square&logo=claude&logoColor=white)
![Codex](https://img.shields.io/badge/Codex-0A0A0A?style=flat-square&logo=openai&logoColor=white)
![ChatGPT](https://img.shields.io/badge/ChatGPT-0A0A0A?style=flat-square&logo=openai&logoColor=white)
![Grok](https://img.shields.io/badge/Grok-0A0A0A?style=flat-square&logo=x&logoColor=white)
![Cursor](https://img.shields.io/badge/Cursor-0A0A0A?style=flat-square&logo=cursor&logoColor=white)
![Gemini CLI](https://img.shields.io/badge/Gemini_CLI-0A0A0A?style=flat-square&logo=googlegemini&logoColor=white)
![Muse](https://img.shields.io/badge/GitHub_Copilot-0A0A0A?style=flat-square&logo=githubcopilot&logoColor=white)
![Any agent](https://img.shields.io/badge/any_agent-FF4D00?style=flat-square)

Archintera 视频制作便携标准与技能包。任何 AI agent（Claude Code / Codex / Grok / ChatGPT 等）读本仓库即可照标准制作视频：先判轨，再按技能执行，确认门停等用户，交付前过 QA。不依赖付费剪辑工具；管线为图生视频模型 + 代码渲染（HTML / React / Pillow）+ ffmpeg。

## 30 秒上手

1. 把本仓库地址给 agent。
2. agent 先读 [`AGENTS.md`](AGENTS.md)（总则：确认门、证据纪律、外部技能审查）与根 [`SKILL.md`](SKILL.md)（总路由 + 封面/字幕核心标准摘要）。
3. 用 [`skills/video-router/SKILL.md`](skills/video-router/SKILL.md) 判轨：图生视频 / 代码视频 / 口播解说，五要素确认单经用户确认后锁定引擎。
4. 按判轨结果加载对应技能执行；封面用 `scripts/cover.py` 参数化生成，字幕用 `scripts/subtitle.py` 胶囊条烧录。
5. 交付前过 [`skills/shot-qa/SKILL.md`](skills/shot-qa/SKILL.md) 终检；发布走 [`skills/cover-and-pack/SKILL.md`](skills/cover-and-pack/SKILL.md) 投稿包，成片经用户验收才发，不代发。

## 7 技能索引（第一批，2026-12-30 定版）

| 技能 | 职责 | 入口 |
|---|---|---|
| video-router | 判轨表、五要素确认单、引擎锁定 | [`skills/video-router/SKILL.md`](skills/video-router/SKILL.md) |
| i2v-prompts | 镜头卡、四块冻结提示词、资产引用、尾帧续镜 | [`skills/i2v-prompts/SKILL.md`](skills/i2v-prompts/SKILL.md) |
| shot-qa | 真运动判定、解剖 BLOCK、证据纪律、独立终检 | [`skills/shot-qa/SKILL.md`](skills/shot-qa/SKILL.md) |
| code-video | 三引擎分工、环境固化、确定性渲染 | [`skills/code-video/SKILL.md`](skills/code-video/SKILL.md) |
| voiceover | 固定配音声、旁白先行、响度与听检 | [`skills/voiceover/SKILL.md`](skills/voiceover/SKILL.md) |
| captions | 胶囊字幕规范、Caption JSON 契约、安全区 | [`skills/captions/SKILL.md`](skills/captions/SKILL.md) |
| cover-and-pack | 封面骨架三规格、投稿字段、发布 dry-run | [`skills/cover-and-pack/SKILL.md`](skills/cover-and-pack/SKILL.md) |

配套：[`templates/shot-card.md`](templates/shot-card.md) 镜头卡模板；[`atlas/LEDGER.md`](atlas/LEDGER.md) 外部仓库登记账本；[`docs/research-2026-12-30.md`](docs/research-2026-12-30.md) 深研与引擎试用结论。

## 引擎判轨（代码视频）

| 引擎 | 定位 | 状态 |
|---|---|---|
| HyperFrames（HeyGen，Apache-2.0） | HTML 原生排版/字幕/名牌，单文件可交接 | **主候选**，隔离试用通过，待用户定版 |
| Remotion（两级许可） | React 组件化，生态与镜头卡现成 | 备选/对照，隔离试用通过 |
| Pillow 逐帧（自有脚本） | 绘画型、逐帧绘制 | 现行管线，保留 |
| 自有薄引擎（HTML 逐帧 seek + 截图 + ffmpeg） | 无许可与漏斗、交接最轻 | **待定提案，未定版**，未做原型验证 |

判轨细则与环境固化配置见 [`skills/code-video/SKILL.md`](skills/code-video/SKILL.md)。

## 2026-12-30 同题隔离试用结果

同题规格：6 秒 / 1920×1080 / 30fps / 黑白编辑风，大标题淡入上移、石榴红横条展开、底部灰半透明胶囊字幕、右上角小字，无音频。两引擎均在隔离目录安装运行：无全局安装、无登录、无 API key、无付费、无云渲染。

| 项 | HyperFrames 0.10.81 | Remotion 4.0.552 |
|---|---|---|
| 成片 | h264 / 1920×1080 / 30fps / 180 帧 / 6.000s，153.1 KB | h264 / 1920×1080 / 30fps / 180 帧 / 6.000s，约 103 KB |
| 编写 | 单个 index.html，约 3 分钟 | 3 个源文件，约 2 分钟 |
| 渲染 | 首渲 19.0s，重渲 17.1s | 首渲 2 分 27 秒（含自动下载浏览器 241MB），二次 19.7s |
| 体积 | node_modules 约 149MB（另 npm cache 84MB） | 渲染后 node_modules 约 757MB |
| 确定性 | 重渲 md5 逐位一致 | 重渲 md5 逐位一致 |
| 抽帧目检 | 1s/3s/5.5s 通过，中文无乱码 | 1s/3s/5.5s 通过，中文无乱码 |
| 踩坑 | 无系统 Chrome 须手动指定浏览器路径+关 sandbox；缓存默认写 home 须显式收回；模板 GSAP 走 CDN 须改本地引用；init 默认往 agent 目录装 skills 须加 `--skip-skills` | 几乎零坑；字体靠系统栈未内嵌，定版应锁字体 |

结论：编写与热机渲染打平；体积、许可、交接 HyperFrames 胜；开箱程度、生态 Remotion 胜。详见 [`docs/research-2026-12-30.md`](docs/research-2026-12-30.md)。

## 许可边界（外部项目）

- **OpenMontage（AGPLv3）**：只学结构与治理方法，其代码与技能原文**不抄入本仓**，避免传染公开仓。
- **Remotion（两级许可，非标准开源）**：个人 / ≤3 名员工营利组织 / 非营利可免费商用；禁止复制改源码卖衍生品；5.0 许可小改动待核。本仓引用不暗示其开源。
- **remotion-dev/skills**：仓内无 LICENSE，文本只引用链接、不复制；其中 license 技能含购买引导，不进自动流程。
- **HyperFrames（Apache-2.0）**：可商用无门槛；其 Studio/credits/share 登录属商业漏斗，进流程前设人工确认门，本地零 key 路径与云端路径分开。
- 其余外部仓库的星数、许可证、评级与学/不学清单见 [`atlas/LEDGER.md`](atlas/LEDGER.md)。外部技能装前先登记审查，隔离试用先行。

## 公开仓边界

本仓只放技能规矩、模板、脚本与研究结论。**未投稿作品、角色 IP、项目素材、成片文件不进本仓**，留在本地。转载/引用他人作品须署名原作者、带判断句，不裸转发。

作者：JORGUTYN / INF. STUDIO · Archintera 界构实验室

许可证：[MIT](LICENSE)。Framekit / Archintera 名称与标识不随许可证授权。
