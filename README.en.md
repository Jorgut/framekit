<h1 align="center">
  <img src="docs/brand/framekit.svg" width="640" alt="FrameKit" />
</h1>

<p align="center">
  <a href="README.md">中文</a> ·
  <a href="docs/brand/iris.html">Interactive Iris demo</a> (download the HTML file and open in a browser)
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

Archintera's portable video-production standard and skill pack. Any AI agent (Claude Code / Codex / Grok / ChatGPT, etc.) can read this repository and produce video to the standard: route first, execute by skill, stop at confirmation gates, pass QA before delivery. No paid editing tools required; the pipeline is image-to-video models + code rendering (HTML / React / Pillow) + ffmpeg.

## 30-second start

1. Give the agent this repository's address.
2. The agent reads [`AGENTS.md`](AGENTS.md) first (house rules: confirmation gates, evidence discipline, external-skill review), then the root [`SKILL.md`](SKILL.md) (router + core cover/subtitle standard).
3. Route with [`skills/video-router/SKILL.md`](skills/video-router/SKILL.md): image-to-video / code video / voiceover explainer; the five-element confirmation sheet is approved by the user before the engine is locked.
4. Load the matching skill and execute; covers are generated parametrically with `scripts/cover.py`, subtitles burned in as capsule bars with `scripts/subtitle.py`.
5. Pass the [`skills/shot-qa/SKILL.md`](skills/shot-qa/SKILL.md) final check before delivery; publishing goes through the [`skills/cover-and-pack/SKILL.md`](skills/cover-and-pack/SKILL.md) submission pack, and nothing ships before user acceptance — never auto-posted.

## Skill index (first batch of 7, finalized 2026-12-30)

| Skill | Responsibility | Entry |
|---|---|---|
| video-router | Routing table, five-element confirmation sheet, engine lock | [`skills/video-router/SKILL.md`](skills/video-router/SKILL.md) |
| i2v-prompts | Shot cards, four-block frozen prompts, asset references, last-frame continuation | [`skills/i2v-prompts/SKILL.md`](skills/i2v-prompts/SKILL.md) |
| shot-qa | True-motion judging, anatomy BLOCKs, evidence discipline, independent final check | [`skills/shot-qa/SKILL.md`](skills/shot-qa/SKILL.md) |
| code-video | Three-engine division of labor, environment pinning, deterministic rendering | [`skills/code-video/SKILL.md`](skills/code-video/SKILL.md) |
| voiceover | Fixed voice, narration-first timing, loudness and listening checks | [`skills/voiceover/SKILL.md`](skills/voiceover/SKILL.md) |
| captions | Capsule subtitle spec, Caption JSON contract, safe areas | [`skills/captions/SKILL.md`](skills/captions/SKILL.md) |
| cover-and-pack | Three-size cover skeleton, submission fields, publish dry-run | [`skills/cover-and-pack/SKILL.md`](skills/cover-and-pack/SKILL.md) |

Companions: [`templates/shot-card.md`](templates/shot-card.md) shot-card template; [`atlas/LEDGER.md`](atlas/LEDGER.md) external-repository ledger; [`docs/research-2026-12-30.md`](docs/research-2026-12-30.md) deep-research and engine-trial conclusions. Contributions: see [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Engine routing (code video)

| Engine | Role | Status |
|---|---|---|
| HyperFrames (HeyGen, Apache-2.0) | HTML-native layout/subtitles/nameplates, single-file handoff | **Primary candidate**, isolated trial passed, awaiting maintainer decision |
| Remotion (two-tier license) | React components, mature ecosystem and shot cards | Fallback / benchmark, isolated trial passed |
| Pillow frame-by-frame (own scripts) | Painterly, drawn frame by frame | Current pipeline, kept |
| Own thin engine (HTML frame-seek + screenshot + ffmpeg) | No license or funnel, lightest handoff | **Undecided proposal, not finalized**, no prototype validated yet |

Routing rules and pinned environment configuration: [`skills/code-video/SKILL.md`](skills/code-video/SKILL.md).

## Isolated same-brief trial, 2026-12-30

Brief: 6 seconds / 1920×1080 / 30fps / black-and-white editorial style, large title fading up, pomegranate-red bar expanding, grey translucent capsule subtitle at the bottom, small text top-right, no audio. Both engines were installed and run in isolated directories: no global installs, no logins, no API keys, no payments, no cloud rendering.

| Item | HyperFrames 0.10.81 | Remotion 4.0.552 |
|---|---|---|
| Output | h264 / 1920×1080 / 30fps / 180 frames / 6.000s, 153.1 KB | h264 / 1920×1080 / 30fps / 180 frames / 6.000s, ~103 KB |
| Authoring | Single index.html, ~3 minutes | 3 source files, ~2 minutes |
| Rendering | First render 19.0s, re-render 17.1s | First render 2m 27s (incl. auto-downloaded 241MB browser), second 19.7s |
| Footprint | node_modules ~149MB (plus 84MB npm cache) | node_modules ~757MB after rendering |
| Determinism | Re-render md5 bit-identical | Re-render md5 bit-identical |
| Frame checks | 1s/3s/5.5s passed, Chinese text clean | 1s/3s/5.5s passed, Chinese text clean |
| Gotchas | Without system Chrome: manual browser path + sandbox off; cache defaults to home, must be redirected; template GSAP loads from CDN, must be made local; `init` installs skills into the agent directory by default, needs `--skip-skills` | Almost none; fonts rely on the system stack, not embedded — pin fonts before finalizing |

Verdict: authoring and warm rendering are tied; HyperFrames wins on footprint, license, and handoff; Remotion wins on out-of-the-box setup and ecosystem. Details: [`docs/research-2026-12-30.md`](docs/research-2026-12-30.md).

## License boundaries (external projects)

- **OpenMontage (AGPLv3)**: learn structure and governance only; its code and skill text are **not copied into this repository**, to avoid infecting a public repo.
- **Remotion (two-tier license, not standard open source)**: free commercial use for individuals / for-profit orgs with ≤3 employees / nonprofits; copying and modifying the source to sell derivatives is prohibited; a small 5.0 license change is still to be verified. References here do not imply it is open source.
- **remotion-dev/skills**: no LICENSE in the repo; text is linked, never copied; its license skill contains purchase prompts and stays out of automated flows.
- **HyperFrames (Apache-2.0)**: commercial use with no threshold; its Studio/credits/share logins are a commercial funnel — human confirmation gates apply before entering any flow, and the local zero-key path stays separate from the cloud path.
- Star counts, licenses, ratings, and learn/don't-learn lists for the remaining external repositories: [`atlas/LEDGER.md`](atlas/LEDGER.md). External skills are registered and reviewed before installation; isolated trials come first.

## Public-repository boundary

This repository holds only skill rules, templates, scripts, and research conclusions. **Unsubmitted works, character IP, project assets, and finished video files do not enter this repository**; they stay local. Reposting or quoting others' work requires crediting the original author with your own judgment line — never a bare repost.

Author: JORGUTYN / INF. STUDIO · Archintera

License: [MIT](LICENSE). The Framekit / Archintera names and marks are not licensed under it.
