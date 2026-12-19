---
name: anatomy-studio
description: Inspect body sections, landmarks and proportion drift in Blender. Use for anatomical sculpt review, figure proportions or horizontal mesh section comparisons.
---

# Anatomy Studio

Review a neutral front, back, side and three-quarter study. Use the local plates for structure. Gray409 covers the back, Gray410 the front shoulder, Gray434 the back of the thigh and Gray1237 the palm. Do not infer one ideal body ratio from anatomy illustrations.

## Measure form

Use --mesh Body --levels 0.83 0.95 1.05 1.17 --out section-study with actual world Z values from the character. Keep the same scale, axes and pose across versions. Look at sections.svg and sections.json. The outlines share a scale. Each section includes every intersected part of the named evaluated mesh. Isolate a torso on a temporary study copy if arms interfere. Move the level slightly when a plane grazes a vertex ring. The length sums every segment, including separate loops and internal surfaces. Do not call it waist circumference without verifying a single clean loop.

1. Register crown, chin, clavicles, ribs, crest, knees and planted heels against the approved concept. Normalize vertical distances to height. Treat hair and shoes separately. Use facial-studio's camera point map for projected body proportions.
2. Sample above and below the rib margin, narrow waist, hip crest and widest seat. Inspect changes in width and depth independently. For a suspicious flat or bulge, add adjacent slices before smoothing. Follow the rib ellipse, flank, gluteal fold, thigh turn and asymmetry through multiple planes.
3. Inspect front and rear shoulder folds while reaching, the elbow under roll, the seated thigh and the plantar contact patch. Use Character Foundry review.py for mirrored distances, pose strain and normal variation. A warm patch on a crease may be intended. Compare it with clay shading and a moving highlight.
4. For a weak silhouette, edit the broad volume first. For a local spike inspect poles, accidental doubles and weight changes. Re-run the same sections and inspect the opposite view before keeping the edit.

## Local usage

From this skill folder use an absolute trusted Blender executable and a saved local study copy. Example prefix in PowerShell follows. Append the arguments above after the double dash. Use fresh paths. Warn before expensive renders.

Set $Blender to the full path of your trusted Blender executable. Replace example filenames with your own paths.

```powershell
& $Blender -b --factory-startup --disable-autoexec "./Copy.blend" -t 2 --python-exit-code 1 --python ".\scripts\study.py" --
```

[Study library](../character-foundry/library/index.html) and [source records](../character-foundry/library/sources.json) are local. Consult the relevant plates only. Do not publish private study inputs or imply that these offline diagnostics establish in-game quality.
