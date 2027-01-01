<h1 align="center">
  <img src="docs/brand/framekit.svg" width="640" alt="FrameKit" />
</h1>

<p align="center">
  <strong>面向 AI 助手的视频制作工具包</strong><br />
  8 项制作技能 · 短片制作单与镜头卡 · 预算、封面与字幕脚本
</p>

<p align="center">
  <a href="https://github.com/Jorgut/framekit/stargazers"><img src="https://img.shields.io/github/stars/Jorgut/framekit?style=flat-square&amp;color=FF4D00" alt="GitHub stars" /></a>
  <a href="https://github.com/Jorgut/framekit/commits/main/"><img src="https://img.shields.io/github/last-commit/Jorgut/framekit?style=flat-square&amp;color=0A0A0A" alt="最近提交" /></a>
  <a href="#制作技能"><img src="https://img.shields.io/badge/skills-8-FF4D00?style=flat-square" alt="8 项制作技能" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-FF4D00?style=flat-square" alt="MIT 许可证" /></a>
</p>

<p align="center">
  <strong>AI Agent 兼容性</strong> · 需能读取项目中的 Markdown 文件<br />
  <img src="https://img.shields.io/badge/Claude_Code-0A0A0A?style=flat-square&amp;logo=claude&amp;logoColor=white" alt="Claude Code" />
  <img src="https://img.shields.io/badge/Codex-0A0A0A?style=flat-square&amp;logo=openai&amp;logoColor=white" alt="Codex" />
  <img src="https://img.shields.io/badge/ChatGPT-0A0A0A?style=flat-square&amp;logo=openai&amp;logoColor=white" alt="ChatGPT" />
  <img src="https://img.shields.io/badge/Grok-0A0A0A?style=flat-square&amp;logo=x&amp;logoColor=white" alt="Grok" />
  <img src="https://img.shields.io/badge/Cursor-0A0A0A?style=flat-square&amp;logo=cursor&amp;logoColor=white" alt="Cursor" />
  <img src="https://img.shields.io/badge/Gemini_CLI-0A0A0A?style=flat-square&amp;logo=googlegemini&amp;logoColor=white" alt="Gemini CLI" />
  <img src="https://img.shields.io/badge/GitHub_Copilot-0A0A0A?style=flat-square&amp;logo=githubcopilot&amp;logoColor=white" alt="GitHub Copilot" />
  <img src="https://img.shields.io/badge/Muse-0A0A0A?style=flat-square" alt="Muse" />
  <img src="https://img.shields.io/badge/any_agent-FF4D00?style=flat-square" alt="其他可读取项目文档的 AI 助手" />
</p>

<p align="center">
  <a href="README.en.md">English</a> ·
  <a href="docs/brand/iris.html">Iris 互动版</a>（下载 HTML 后用浏览器打开）
</p>

FrameKit 帮助创作者和 AI 助手把一段创作需求整理成分镜、配音计划和字幕时间表，再逐镜检查画面与声音。适用于图生视频、代码动画和口播解说。

## 快速开始

把仓库地址和任务说明一起发给能读取项目文件的 AI 助手。下面是一条示例指令。

> 我有一段 45 秒的讲解录音和 6 张图书馆照片。请按 FrameKit 的标准，规划一条 9:16 的竖屏短片，讲清天窗怎样把自然光引入阅览室。先列出每个镜头用哪张照片、对应哪句旁白、持续多久。等我确认后再制作。

助手先读[协作规则](AGENTS.md)和[制作指南](SKILL.md)，与你确认主题、风格、画幅、时长和声音，再选择制作方式。交付前，助手检查画面、声音和字幕，由你审看成片并决定是否发布。

## 制作技能

| 任务 | 具体工作 |
| --- | --- |
| [制定方案](skills/video-router/SKILL.md) | 根据内容、素材和交付要求，为每个段落选择制作方式。 |
| [导演与编剧](skills/film-direction/SKILL.md) | 用五个岗位梳理故事、表演、美术、摄影与技术执行，按九项要求复审。 |
| [设计镜头](skills/i2v-prompts/SKILL.md) | 记录角色、场景、动作和镜头衔接，保持相邻镜头连贯。 |
| [制作动画](skills/code-video/SKILL.md) | 用代码编排文字、图表和逐帧动画。 |
| [安排配音](skills/voiceover/SKILL.md) | 按录音的实际时长调整镜头节奏，统一响度。 |
| [编排字幕](skills/captions/SKILL.md) | 对齐语音与字幕，按画幅检查换行和安全区。 |
| [检查成片](skills/shot-qa/SKILL.md) | 核对动作、声画同步和导出规格，标记需要修正的帧。 |
| [准备交付](skills/cover-and-pack/SKILL.md) | 制作封面，整理标题、简介和投稿所需文件。 |

## 四档制作预算

> 用 FrameKit 专业制作档，给一部 90 秒短片安排最多 6 小时。先测试最难的动作，尽早交出内部全片预览。每轮问五个具体问题，按画面和声音修复，独立复验后再交付。

从仓库根目录运行[预算脚本](scripts/film_plan.py)，只需 Python 3。选一档即可。

```sh
python3 scripts/film_plan.py --mode quick           # 快速样片，30 分钟
python3 scripts/film_plan.py --mode standard        # 标准制作，2 小时
python3 scripts/film_plan.py --mode professional --duration-seconds 90  # 专业制作，6 小时
python3 scripts/film_plan.py --mode extended --hours 18  # 深度制作，12 至 24 小时，默认 12
```

已用时间通过 `--elapsed-minutes` 传入。将输出的阶段截止点和剩余分钟填入[制作单](templates/film-brief.md)。片长与制作预算独立。脚本只生成计划，不自动计时或渲染。内部目标 95/100，未核验项如实记录。

## 模板与脚本

- [镜头卡模板](templates/shot-card.md)记录单个镜头的意图、素材版本、时长和衔接方式。
- [封面脚本](scripts/cover.py)生成 1920 × 1080、1080 × 1920 或 1080 × 1440 的封面。
- [字幕脚本](scripts/subtitle.py)在单帧画面上绘制带半透明底色的字幕。

请将原始录音、人物素材和成片保存在自己的项目目录中，避免提交到公开仓库。

## 作者与授权

JORGUTYN / INF. STUDIO · ARXINTERA

代码与文档采用 [MIT 许可证](LICENSE)。FrameKit 和 ARXINTERA 的名称与标识不在授权范围内。
