# VRChat Avatar Skills

Six skills for AI assistants working with Blender and Unity. Start with [AGENTS.md](AGENTS.md) for the full workflow and links to optional third-party tools.

## Use with your assistant

1. [Download the ZIP](https://github.com/lag0matic/vrchat-avatar-skills/archive/refs/heads/main.zip) and extract it. Keep the folders inside `skills/` together so the study library links work.
2. Give your assistant access to the extracted folder. Ask it to read AGENTS.md and the relevant SKILL.md. For a skill-aware assistant, copy the six individual folders into its skills directory, checking for existing versions first.
3. Try this first request.

> Read AGENTS.md and vrchat-avatar-review. Inspect my working copy without editing it. Trace the jacket toggle from the menu to the mesh and explain how to test it after a reload.

| Start here | What you can check |
| --- | --- |
| [VRChat Avatar Review](skills/vrchat-avatar-review/SKILL.md) | Wardrobe conflicts, tracking, shaders, sync and release readiness |
| [Character Foundry](skills/character-foundry/SKILL.md) | Original character construction, four-view silhouettes and pose changes |
| [Anatomy Studio](skills/anatomy-studio/SKILL.md) | Cross sections at chosen heights |
| [Facial Studio](skills/facial-studio/SKILL.md) | Camera-aligned landmarks and expression drift |
| [Garment Studio](skills/garment-studio/SKILL.md) | Fit checks and stitches along selected mesh edges |
| [Material Studio](skills/material-studio/SKILL.md) | Six lighting setups and tileable fabric maps |

## Run a small test

The guides work as text. The optional Python helpers use Blender's built-in Python except for weave.py, which uses standalone Python with NumPy and Pillow. From the extracted root with Blender on PATH, run this against its factory cube. Choose a fresh output directory each time.

```sh
blender -b --factory-startup --disable-autoexec -t 2 --python-exit-code 1 --python skills/character-foundry/scripts/review.py -- --mesh Cube --size 64 --out cube-review
```

Open `cube-review/00.png` and `report.json`. For your own mesh, use a trusted study copy and follow the [review guide](skills/character-foundry/references/review.md). Keep reports private. Facial overlays embed your reference image and garment studies save a copy of your scene.

Open [the study library](skills/character-foundry/library/index.html) locally in a browser. The [source index](skills/character-foundry/library/sources.json) records the Gray anatomy plates, procedural examples and file hashes. No avatar models or Unity packages are included.
