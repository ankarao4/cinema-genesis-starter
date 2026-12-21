# CINEMA GENESIS
**One prompt. Unlimited cinematic possibilities.**

CINEMA GENESIS is a local-first, provider-agnostic AI video production starter designed to be operated by **Claude Code** or **Google Antigravity**. It is a repository and production toolkit, not a hosted app or website.

It turns a creative brief into a structured production plan: concept, script, storyboard, shot list, visual direction, audio plan, provider tasks, Blender scene instructions, and an edit/render checklist.

> This starter is currently planning-first. Actual video, image, voice and music generation requires real provider adapters, credentials, compatible models and hardware. It does not claim universal language support or 10,000 verified styles.

## Quick start

```bash
git clone https://github.com/ankarao4/cinema-genesis-starter.git
cd cinema-genesis-starter
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python -m cinema_genesis "A cinematic sci-fi battle in a ruined city"
```

The CLI creates a production plan under `outputs/`. It works in planning-only mode without API keys.

## Features
- One-prompt production planning
- Scene beats, camera language, motion, VFX and audio cues
- Extensible YAML style presets
- Claude Code and Google Antigravity workflows
- Blender Python scene scaffold
- 1080p and 4K delivery planning
- Multilingual production brief fields and subtitle/voice workflow guidance
- Demo manifests and storyboard references

## Repository map
- `cinema_genesis/`: Python CLI, director, planner and provider interface
- `styles/`: style taxonomy and presets
- `prompts/`: master director prompt
- `blender/`: Blender scene scaffold
- `workflows/`: Claude Code and Antigravity instructions
- `demos/`: sample production manifests and storyboard assets
- `docs/`: setup, provider, language and safety guidance

## Important limitations
The starter's default provider is a mock planner. It does not produce MP4 files until real generation adapters and a render pipeline are configured. The demo directory contains storyboard assets and manifests, not finished demo videos.

## License
MIT for original source code in this repository. Third-party models, APIs, fonts, sound libraries, textures and media retain their own licenses.
