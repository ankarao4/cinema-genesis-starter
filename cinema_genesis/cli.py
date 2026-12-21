import argparse
import json
from pathlib import Path
from .director import build_production_plan

def main():
    parser = argparse.ArgumentParser(description="CINEMA GENESIS one-prompt video director")
    parser.add_argument("prompt", nargs="*", help="Video idea or production brief")
    parser.add_argument("--language", default="English")
    parser.add_argument("--duration", default="60 seconds")
    parser.add_argument("--resolution", choices=["1080p", "4K", "both"], default="both")
    parser.add_argument("--interactive", action="store_true")
    args = parser.parse_args()
    prompt = " ".join(args.prompt).strip()
    if not prompt and args.interactive:
        print("Tell me your video idea:")
        prompt = input("> ").strip()
    if not prompt:
        parser.error("Provide a prompt or use --interactive")
    plan = build_production_plan(prompt, language=args.language, duration=args.duration, resolution=args.resolution)
    out = Path("outputs")
    out.mkdir(exist_ok=True)
    (out / "production_plan.json").write_text(json.dumps(plan, indent=2, ensure_ascii=False), encoding="utf-8")
    (out / "production_plan.md").write_text(render_markdown(plan), encoding="utf-8")
    print("Production package created in outputs/")

def render_markdown(plan):
    lines = [f"# {plan['title']}", "", plan["creative_brief"], "", "## Production settings",
             f"- Duration: {plan['duration']}", f"- Language: {plan['language']}",
             f"- Delivery: {plan['resolution']}", "", "## Scenes"]
    for scene in plan["scenes"]:
        lines += [f"### Scene {scene['number']}: {scene['title']}", f"- Time: {scene['time']}",
                  f"- Visual: {scene['visual']}", f"- Camera: {scene['camera']}",
                  f"- Motion: {scene['motion']}", f"- VFX: {scene['vfx']}", f"- Audio: {scene['audio']}", ""]
    lines += ["## Final checklist", "- Generate or render each shot", "- Check character and environment continuity",
              "- Mix dialogue, ambience, SFX and music", "- Export selected masters", "- Review captions and licensing"]
    return "\n".join(lines)
