---
name: garment-studio
description: Build stitch paths and test clothing through poses in Blender. Use for custom garment seams, weight fitting or pose clearance diagnosis.
---

# Garment Studio

Fit an editable garment mesh against a neutral body. Start with pattern seams, intended openings, grain and hem thickness. Use a separate duplicate for offset or weight transfer. Keep enough ease where the body folds. Add tension from anchor points and compression folds on the inside bend. Restrict body shrink to covered opaque regions. Keep translucent panels, waist and cuffs under review. Check reference seam.svg and the weave samples before adding fine detail.

## Topstitch study

Use --mesh Shirt --path 15 16 17 18 --pitch 0.005 --radius 0.00025 --out stitched.blend with an ordered list of adjacent base vertex indices. Repeat the first vertex to close a loop. Sizes are world units. Check outward normals and use a neutral, unapplied pose. The tool makes evenly spaced beveled curve dashes on a new scene copy. Check high curvature and corners. This is an unbound detail source. Bake it to normal and mask textures for distant or mobile views or bind it deliberately before animation. Use material-studio for tileable fabric data.

## Motion and removal

- Inspect weights at the inner thigh, chest, underarm, sleeve and waistband. Check that cloth follows its local attachment. Compare adjacent layers separately. Keep accessory hardware rigid where needed.
- If installed and compatible, use the optional sibling blender-clothing/scripts/garment.py in the same Blender command with --body Body --check Shirt --frames 1,10,20,30,40 to review a saved action. Choose real keyed frames including rest, reach, seated, spread and twist. Test body sliders and the frames around the worst case. Check the JSON pass flag even if Blender exits cleanly. Zero sampled coverage is inconclusive. Normal rays can miss grazing intersections, gaps and layer crossings. Inspect matching underside and silhouette views.
- For interactive garments confirm the handle placement, release group and permissions. Check short pulls, full stretch, interrupted dissolve, re-equip, stored choices, coverage masks and remote visibility. For a new garment do not assume the production avatar's permissions. Verify final triangles and material counts after baking and export.

## Local usage

From this skill folder use an absolute trusted Blender executable and a saved local study copy. Example prefix in PowerShell follows. Append the arguments above after the double dash. Use fresh paths. Warn before expensive renders.

Set $Blender to the full path of your trusted Blender executable. Replace example filenames with your own paths.

```powershell
& $Blender -b --factory-startup --disable-autoexec "./Copy.blend" -t 2 --python-exit-code 1 --python ".\scripts\study.py" --
```

[Study library](../character-foundry/library/index.html) and [source records](../character-foundry/library/sources.json) are local. Consult the relevant plates only. Do not publish private study inputs or imply that these offline diagnostics establish in-game quality.
