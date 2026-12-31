<h1 align="center">
  <img src="docs/brand/framekit.svg" width="640" alt="FrameKit" />
</h1>

<p align="center">
  <strong>A video production toolkit for AI agents</strong><br />
  7 production skills · A shot card template · Cover and caption scripts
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
| [Design shots](skills/i2v-prompts/SKILL.md) | Track characters, settings, actions and transitions to maintain continuity. |
| [Animate with code](skills/code-video/SKILL.md) | Sequence typography, charts and frame-by-frame animation. |
| [Time the voiceover](skills/voiceover/SKILL.md) | Match shot timing to the recorded narration and balance loudness. |
| [Set captions](skills/captions/SKILL.md) | Align captions with speech and check line breaks and safe areas for each aspect ratio. |
| [Review the cut](skills/shot-qa/SKILL.md) | Check motion, audio sync and export settings. Flag frames for revision. |
| [Prepare delivery](skills/cover-and-pack/SKILL.md) | Create covers and assemble the title, description and submission files. |

## Template and scripts

- The [shot card template](templates/shot-card.md) records each shot’s purpose, asset versions, duration and transitions.
- The [cover script](scripts/cover.py) generates covers at 1920 × 1080, 1080 × 1920 or 1080 × 1440.
- The [caption script](scripts/subtitle.py) draws a caption with a translucent background on a single frame.

Keep original recordings, personal images and finished videos in your own project directory, outside the public repository.

## Credits and license

JORGUTYN / INF. STUDIO · Archintera

The [MIT License](LICENSE) covers the code and documentation. The FrameKit and Archintera names and logos are excluded.
