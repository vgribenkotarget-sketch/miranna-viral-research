"""
Weekly pipeline orchestrator — runs Stages 1-4 in order.

  1. collect_research.py   -> research.csv            (ScrapeCreators trend watch)
  2. analyze_videos.py     -> research_analyzed.csv   (Gemini watches the reels)
  3. synthesize.py         -> content_plan.json       (Claude: patterns + briefs)
  4. generate_media.py     -> output/<id>/video.mp4   (Nano Banana -> Kling)

Designed to run headless in GitHub Actions once a week. Each stage is a separate
module so a stage can be re-run alone. A stage failure stops the run with a clear
message (no point analyzing without data). Set STAGES=1,2,3 to run a subset, or
DRY_RUN=1 to stop before the paid Kling step.
"""
import os
import runpy
import sys
import traceback

STAGES = {
    "1": ("collect_research", "Trend watch (ScrapeCreators)"),
    "2": ("analyze_videos", "Watch & analyze video (Gemini)"),
    "3": ("synthesize", "Patterns + product-fit + briefs (Claude)"),
    "4": ("generate_media", "First frame (Nano Banana) -> video (Kling)"),
}

REQUIRED_ENV = {
    "1": ["SCRAPECREATORS_API_KEY"],
    "2": ["GEMINI_API_KEY"],
    # Stage 3 needs the Claude subscription token (claude_cli backend) or an API key.
    "3": ["CLAUDE_CODE_OAUTH_TOKEN"] if os.environ.get("SYNTH_BACKEND", "claude_cli") == "claude_cli"
         else ["ANTHROPIC_API_KEY"],
    "4": ["GEMINI_API_KEY"] + (["KLING_API_KEY"] if os.environ.get("KLING_AUTH", "bearer") == "bearer"
                               else ["KLING_ACCESS_KEY", "KLING_SECRET_KEY"]),
}


def run():
    want = os.environ.get("STAGES", "1,2,3,4").split(",")
    if os.environ.get("DRY_RUN") == "1":
        want = [s for s in want if s != "4"]
        print("DRY_RUN=1 — skipping Stage 4 (paid Kling generation)")
    want = [s.strip() for s in want if s.strip() in STAGES]

    for s in want:
        missing = [k for k in REQUIRED_ENV[s] if not os.environ.get(k)]
        if missing:
            print(f"\n=== STAGE {s} SKIPPED — missing env: {', '.join(missing)} ===")
            if s in ("1", "2", "3"):
                sys.exit(f"Stage {s} is required but its secrets are missing.")
            continue

        mod, label = STAGES[s]
        print(f"\n{'='*60}\n=== STAGE {s}: {label}\n{'='*60}")
        try:
            runpy.run_module(mod, run_name="__main__")
        except SystemExit as e:
            if e.code:
                print(f"Stage {s} exited: {e.code}")
                raise
        except Exception:
            traceback.print_exc()
            sys.exit(f"Stage {s} ({mod}) failed — stopping pipeline.")

    print("\nPipeline complete.")


if __name__ == "__main__":
    run()
