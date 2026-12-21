"""Creative director: converts one brief into a structured, editable plan."""
from .planner import make_scenes

def build_production_plan(prompt, language="English", duration="60 seconds", resolution="both"):
    cleaned = prompt.strip()
    if not cleaned:
        raise ValueError("Prompt cannot be empty")
    title = cleaned.split(".")[0][:80] or "Untitled cinematic"
    brief = (f"Create an original, coherent film from this brief: {cleaned} "
             "Prioritize clear visual storytelling, continuity, motivated camera movement, "
             "readable composition, intentional sound design, and an achievable production scope.")
    return {
        "project": "CINEMA GENESIS", "title": title, "source_prompt": cleaned,
        "creative_brief": brief, "language": language, "duration": duration,
        "resolution": resolution, "aspect_ratio": "16:9", "scenes": make_scenes(cleaned),
        "provider_mode": "planning-only; configure provider adapters for generation",
        "deliverables": ["1080p master", "4K master", "subtitle file", "audio mix", "project archive"]
    }
