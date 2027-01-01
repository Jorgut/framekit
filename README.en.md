<h1 align="center">
  <img src="docs/brand/framekit.svg" width="640" alt="FrameKit" />
</h1>

<p align="center">
  <strong>A video production toolkit for AI agents</strong><br />
  8 production skills · Film brief and shot card · Budget, cover and caption scripts
</p>

<p align="center">
  <a href="https://github.com/Jorgut/framekit/stargazers"><img src="https://img.shields.io/github/stars/Jorgut/framekit?style=flat-square&amp;color=FF4D00" alt="GitHub stars" /></a>
  <a href="https://github.com/Jorgut/framekit/commits/main/"><img src="https://img.shields.io/github/last-commit/Jorgut/framekit?style=flat-square&amp;color=0A0A0A" alt="Last commit" /></a>
  <a href="#production-skills"><img src="https://img.shields.io/badge/skills-8-FF4D00?style=flat-square" alt="8 production skills" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-FF4D00?style=flat-square" alt="MIT License" /></a>
</p>

<p align="center">
  <strong>AI agent compatibility</strong> · Requires access to the project’s Markdown files<br />
  <img src="https://img.shields.io/badge/Claude_Code-0A0A0A?style=flat-square&amp;logo=claude&amp;logoColor=white" alt="Claude Code" />
  <img src="https://img.shields.io/badge/Codex-0A0A0A?style=flat-square&amp;logo=openai&amp;logoColor=white" alt="Codex" />
  <img src="https://img.shields.io/badge/ChatGPT-0A0A0A?style=flat-square&amp;logo=openai&amp;logoColor=white" alt="ChatGPT" />
  <img src="https://img.shields.io/badge/Grok-0A0A0A?style=flat-square&amp;logo=x&amp;logoColor=white" alt="Grok" />
  <img src="https://img.shields.io/badge/Cursor-0A0A0A?style=flat-square&amp;logo=cursor&amp;logoColor=white" alt="Cursor" />
  <img src="https://img.shields.io/badge/Gemini_CLI-0A0A0A?style=flat-square&amp;logo=googlegemini&amp;logoColor=white" alt="Gemini CLI" />
  <img src="https://img.shields.io/badge/GitHub_Copilot-0A0A0A?style=flat-square&amp;logo=githubcopilot&amp;logoColor=white" alt="GitHub Copilot" />
  <img src="https://img.shields.io/badge/Muse-0A0A0A?style=flat-square" alt="Muse" />
  <img src="https://img.shields.io/badge/any_agent-FF4D00?style=flat-square" alt="Any agent with access to the project’s Markdown files" />
</p>

<p align="center">
  <a href="README.md">中文</a> ·
  <a href="docs/brand/iris.html">Interactive Iris demo</a> (download the HTML file and open in a browser)
</p>

FrameKit helps creators and AI agents turn a brief into a shot list, a voiceover plan and timed captions, then review the picture and sound shot by shot. The toolkit covers image-to-video sequences, code-driven animation and narrated videos.

## Quick start

Give an AI agent with access to project files the repository URL and a brief. Here’s a sample request.

> I have a 45-second voice recording and six photos of a library. Use FrameKit to plan a vertical 9:16 video showing how skylights bring daylight into the reading room. List the photo, narration line and duration for each shot. Wait for my approval before production.

The agent reads the [collaboration rules](AGENTS.md) and [production guide](SKILL.md), then confirms the subject, style, aspect ratio, duration and sound with you before choosing a production method. The agent checks the picture, audio and captions before delivery. You review the final cut and decide whether to publish.

## Production skills

| Task | What the agent does |
| --- | --- |
| [Plan the video](skills/video-router/SKILL.md) | Choose a production method for each segment based on the brief, available assets and delivery requirements. |
| [Direct a film](skills/film-direction/SKILL.md) | Coordinate direction, writing, art, cinematography and technical execution across nine production decisions. |
| [Design shots](skills/i2v-prompts/SKILL.md) | Track characters, settings, actions and transitions to maintain continuity. |
| [Animate with code](skills/code-video/SKILL.md) | Sequence typography, charts and frame-by-frame animation. |
| [Time the voiceover](skills/voiceover/SKILL.md) | Match shot timing to the recorded narration and balance loudness. |
| [Set captions](skills/captions/SKILL.md) | Align captions with speech and check line breaks and safe areas for each aspect ratio. |
| [Review the cut](skills/shot-qa/SKILL.md) | Check motion, audio sync and export settings. Flag frames for revision. |
| [Prepare delivery](skills/cover-and-pack/SKILL.md) | Create covers and assemble the title, description and submission files. |

## Four production budgets

> Use FrameKit Professional for a 90-second short with a six-hour production cap. Test the hardest action first. Preview the full cut early. Ask five specific questions per review, revise against picture and sound, then arrange an independent screening.

Choose one plan. Run the [planner](scripts/film_plan.py) from the repository root with Python 3.

```sh
python3 scripts/film_plan.py --mode quick           # Quick Preview, 30 minutes
python3 scripts/film_plan.py --mode standard        # Standard, 2 hours
python3 scripts/film_plan.py --mode professional --duration-seconds 90  # Professional, 6 hours
python3 scripts/film_plan.py --mode extended --hours 18  # Extended, 12 to 24 hours, default 12
```

Pass time already spent with `--elapsed-minutes`. Record deadlines and remaining minutes in the [film brief](templates/film-brief.md). Film length and production time are independent. The script plans only. Timekeeping and rendering stay with the production team. Target 95/100 internally and log unverified items.

## Templates and scripts

- The [shot card template](templates/shot-card.md) records each shot’s purpose, asset versions, duration and transitions.
- The [cover script](scripts/cover.py) generates covers at 1920 × 1080, 1080 × 1920 or 1080 × 1440.
- The [caption script](scripts/subtitle.py) draws a caption with a translucent background on a single frame.

Keep original recordings, personal images and finished videos in your own project directory, outside the public repository.

## Credits and license

JORGUTYN / INF. STUDIO · ARXINTERA

The [MIT License](LICENSE) covers the code and documentation. The FrameKit and ARXINTERA names and logos are excluded.
