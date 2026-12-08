# Scene-Locked: The Milo Animation Formula

[![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/competitions/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/janiyabautista613/scene-locked-milo-animation-formula/rank.svg)](https://make.fun/competitions/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/janiyabautista613/scene-locked-milo-animation-formula/reward.svg)](https://make.fun/competitions/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A production formula for AI animation video of **Milo the Orange Cat and the Rain Lantern** — a prompt template, workflow, tool chain with settings, and a scene-by-scene application that locks the cat's design, sound design, and look across every scene, from the first rainy street to the lantern's glow.

## Run

```sh
python3 main.py
```

Writes the formula (996 characters) to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). Stdlib only.

## The formula at a glance

- **Template:** `[MILO LOCK] + [SHOT] + [ACTION] + [CAMERA/LIGHT] + [SOUND]`, used verbatim in every scene.
- **Character lock:** the same orange tabby kitten — cream chest and muzzle, big green eyes, pink nose, oversized blue raincoat, amber paper lantern — pasted unchanged into every prompt.
- **Sound lock:** rain loop at −18 dB, lantern hum at 220 Hz / −24 dB, soft piano in C major, no dialogue, same mix in all scenes.
- **Tool chain:** Midjourney seed still → Runway Gen-4 image-to-video → Topaz Video AI 4K upscale → CapCut edit, with a frame-by-frame QC check against the seed still.

## License

MIT — see [LICENSE](LICENSE). SPDX-License-Identifier: MIT
