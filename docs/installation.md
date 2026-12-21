# Installation

## Requirements
- Python 3.10 or newer
- Git
- Optional: Blender and FFmpeg
- Optional: ComfyUI running locally or on a trusted GPU host

```bash
git clone https://github.com/ankarao4/cinema-genesis-starter.git
cd cinema-genesis-starter
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python -m cinema_genesis "A cinematic science-fiction chase through a flooded megacity"
```

The planner runs without model weights or API keys. It writes editable JSON and Markdown into `outputs/`.

## Apple Silicon
On an 8 GB Mac, use the planner and Blender for lightweight scenes first. Large diffusion/video models may exceed unified memory. If needed, run ComfyUI on a separate GPU machine and point `COMFYUI_URL` at it. Do not expose an unauthenticated ComfyUI server to the public internet.
