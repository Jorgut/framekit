<h1 align="center">
  <img src="docs/brand/framekit.svg" width="640" alt="FrameKit" />
</h1>

<p align="center">
  <strong>面向 AI 助手的视频制作工具包</strong><br />
  7 项制作技能 · 镜头卡模板 · 封面与字幕脚本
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
| [设计镜头](skills/i2v-prompts/SKILL.md) | 记录角色、场景、动作和镜头衔接，保持相邻镜头连贯。 |
| [制作动画](skills/code-video/SKILL.md) | 用代码编排文字、图表和逐帧动画。 |
| [安排配音](skills/voiceover/SKILL.md) | 按录音的实际时长调整镜头节奏，统一响度。 |
| [编排字幕](skills/captions/SKILL.md) | 对齐语音与字幕，按画幅检查换行和安全区。 |
| [检查成片](skills/shot-qa/SKILL.md) | 核对动作、声画同步和导出规格，标记需要修正的帧。 |
| [准备交付](skills/cover-and-pack/SKILL.md) | 制作封面，整理标题、简介和投稿所需文件。 |

## 模板与脚本

- [镜头卡模板](templates/shot-card.md)记录单个镜头的意图、素材版本、时长和衔接方式。
- [封面脚本](scripts/cover.py)生成 1920 × 1080、1080 × 1920 或 1080 × 1440 的封面。
- [字幕脚本](scripts/subtitle.py)在单帧画面上绘制带半透明底色的字幕。

请将原始录音、人物素材和成片保存在自己的项目目录中，避免提交到公开仓库。

## 作者与授权

JORGUTYN / INF. STUDIO · Archintera

代码与文档采用 [MIT 许可证](LICENSE)。FrameKit 和 Archintera 的名称与标识不在授权范围内。
