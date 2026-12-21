# Providers and generation status

CINEMA GENESIS separates production planning from media generation.

## Current providers
- `mock`: local planning/test provider. It does not generate media.
- `comfyui`: submits an exported ComfyUI API-format workflow to a running ComfyUI server. It returns a queue ID. The workflow must already contain compatible nodes and loaded models.

Set:
```bash
export CINEMA_GENESIS_PROVIDER=comfyui
export COMFYUI_URL=http://127.0.0.1:8188
```

Example from Python:
```python
import json
from cinema_genesis.providers.comfyui import ComfyUIProvider

workflow=json.load(open("workflow_api.json",encoding="utf-8"))
job=ComfyUIProvider().submit(workflow)
print(job)
print(ComfyUIProvider().history(job["prompt_id"]))
```

Export workflows using ComfyUI's API format. A normal UI workflow JSON is not necessarily API format. Model availability, VRAM/RAM requirements, custom nodes and output handling are controlled by the ComfyUI installation.

## Roadmap
Image, video, speech, music and upscaling adapters should be separate modules. Add an adapter only after verifying its actual API or local interface. Never mark a queued job as a completed video.
