#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the production formula for AI animation video of
"Milo the Orange Cat and the Rain Lantern" to /output/entry.txt.
Stdlib only.
"""
import os

ENTRY = (
    "MILO SCENE-LOCK FORMULA - Template (use verbatim each scene): "
    "[MILO LOCK] + [SHOT] + [ACTION] + [CAMERA/LIGHT] + [SOUND]. "
    "MILO LOCK: orange tabby kitten, cream chest and muzzle, big green eyes, "
    "pink nose, oversized blue raincoat, amber paper lantern; same face, proportions "
    "and coat in every shot - paste unchanged. "
    "WORLD: rainy cobbled street, night, teal-blue palette, warm lantern glow, "
    "rain streaks, puddle reflections. "
    "WORKFLOW: 1) Seed still: Midjourney --ar 16:9 --seed 42 --style raw. "
    "2) Animate: Runway Gen-4 image-to-video, 24fps, 5s clips, motion 5, camera locked. "
    "3) Upscale Topaz Video AI 4K. 4) Edit CapCut: 5s cuts, 12f dissolves. "
    "SOUND (same mix all scenes): rain loop -18dB, lantern hum 220Hz -24dB, "
    "soft piano in C major, no dialogue. "
    "SCENES: 1) Milo finds the dark lantern in rain. "
    "2) Lantern lights; rain softens. "
    "3) Milo carries it home via puddles. "
    "4) Lantern warms the window; Milo sleeps. "
    "QC: compare each frame to the seed still; any coat, eye or glow drift = regenerate."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
