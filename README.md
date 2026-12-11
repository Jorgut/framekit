# framekit

Archintera 视频制作便携标准。任何 AI agent（ChatGPT / Claude / WorkBuddy / GrokBot / Codex）读 `SKILL.md` 即可照标准制作视频，不依赖 ChatCut 等付费工具，管线为 Pillow + ffmpeg。

## 怎么用

1. 把本仓库地址（或 SKILL.md 全文）给 agent。
2. agent 按 SKILL.md 的封面骨架、配色、字幕、三种制作模式、配音与自查清单出片。
3. 封面用 `scripts/cover.py` 参数化生成；字幕用 `scripts/subtitle.py` 胶囊条烧录。
4. 交付前过 SKILL.md 的抽帧自查与发布检查。

## 结构

- `SKILL.md` — 完整标准（唯一事实源）
- `scripts/cover.py` — 参数化封面（期号/标题/副题/规格）
- `scripts/subtitle.py` — 灰色胶囊字幕烧录
- `examples/` — GEO 横屏、12 词竖屏/小红书封面示例

作者：JORGUTYN / INF. STUDIO · Archintera 界构实验室
