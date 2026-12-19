---
name: material-studio
description: Compare materials across six controlled lighting setups in Blender. Use for character look development, fabric map creation or lighting comparisons.
---

# Material Studio

Run --mesh Head --mesh Eyes --mesh Hair --size 320 --samples 8 --out lighting-study. Use actual mesh names. The script copies evaluated mesh geometry and assigned materials into an isolated CPU Cycles scene. World Z is up and the face points toward negative Y. Use matching geometry and framing to compare treatments. For hair curves, make a temporary mesh proxy. This is a six-light diagnostic, not a port of Unity shaders, hair simulation, world probes or AudioLink. Blender 5.2 warns about the future removal of World.use_nodes. Check the actual API before future upgrades.

## Compare all six PNGs

Keep exposure fixed. Inspect studio for value separation, overhead for bumps and harsh specular breaks, portrait for lid depth and lip response, daylight for hue drift, club for overly bright emission, and rave for loss of detail under opposing hues. The local library contains the same satin swatch under each setup. Keep the existing scene for a separate approved hero view. Use blender-lighting-lookdev for deliberate camera orbit and backdrop studies.

- Skin. Compare matte clay and diffuse-only first. Add subtle broad roughness variation, then scale-aware scattering when supported. Recheck pale, dark and desaturated colors. Do not bake a fixed directional shadow into skin.
- Eyes and lips. Keep pupil and iris detail under the catchlight. Check highlights at oblique angles and blink. Isolate lip gloss from face roughness.
- Hair. Read the masses in black and then inspect streak direction. Test alpha edges and distant mips. Use blender-hair-grooming for guides or cards.
- Leather, metal and synthetic fabric. Judge reflection width against the same light. Preserve gradients on black and check seam normals at grazing angles. Keep emission separate from base color. Inspect sharp trim with the target shader.
- For VRChat, map base color, tangent normal, packed masks, metallic, smoothness and emission deliberately. Convert roughness to smoothness only where required. Test hue endpoints and pulsed highlights with the actual material in Unity and in-world when authorized.

## Fabric data

With local Python, NumPy and Pillow run python -I -B scripts/weave.py --out new-weave --size 512 --threads 32 --height 0.08. This makes periodic height, roughness and +Y tangent normal PNGs. Use non-color data, tile by physical size and inspect minification. Change green orientation exactly once if the target expects it. This is a synthetic plain weave. Use a separate authored opacity mask for lace.

## Local usage

From this skill folder use an absolute trusted Blender executable and a saved local study copy. Example prefix in PowerShell follows. Append the arguments above after the double dash. Use fresh paths. Warn before expensive renders.

Set $Blender to the full path of your trusted Blender executable. Replace example filenames with your own paths.

```powershell
& $Blender -b --factory-startup --disable-autoexec "./Copy.blend" -t 2 --python-exit-code 1 --python ".\scripts\study.py" --
```

[Study library](../character-foundry/library/index.html) and [source records](../character-foundry/library/sources.json) are local. Consult the relevant plates only. Do not publish private study inputs or imply that these offline diagnostics establish in-game quality.
