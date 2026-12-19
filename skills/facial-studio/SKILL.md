---
name: facial-studio
description: Check face landmarks and expression combinations in Blender. Use for new character face fitting, eyelid and lip seal review or shape-key critique.
---

# Facial Studio

Lock the head pose, expression, camera projection, aspect and distance before comparing geometry. Match the eye line, chin and head width, then hold the framing fixed. Use a second camera for a profile or three-quarter check. Use the local face plate Gray378.png for muscle direction and expression.svg for the lip corner study. A matching outline can hide poor depth.

## Match a reference

Use an approved local PNG and a UTF-8 JSON map beside it. Pick corresponding landmarks manually on the actual mesh. Each value is [object name, vertex index, target X, target Y]. Pixels start at the upper left. The following indices are placeholders for an example head only.

```json
{"size":[1024,1024],"reference":"front.png","points":{"lipL":["Head",40,422,711],"lipR":["Head",83,600,711],"lid":["Head",17,450,409],"chin":["Head",144,512,882]},"pairs":{"mouthWidth":["lipL","lipR"]},"frames":[1,6,12]}
```

Use --map front.json --out front-review. Keep the reference inside the map directory. The active scene camera must match the reference aspect. Use a fixed unshifted render region, stable evaluated vertex indices, and a trusted copy. The tool creates an SVG for each sampled frame with embedded reference pixels, cyan targets and orange projected points. Keep these files private. Read report.json for pixel errors, frame coverage and paired distances. It cannot infer landmarks or occlusion. Recheck visibility and vertex correspondence after topology changes. Use a separate map per target expression. Holding one map across animation measures travel relative to one fixed reference.

## Diagnose the performance

- Use anyone3d for offline closed, open and smile reference marks. Use blender-facial-shapekeys to find unsculpted channels. For actual expression sheets run Character Foundry review.py with the real key names and independent mixed poses.
- Compare brow, eye spacing, globe clearance, lid rims, nostril base, philtrum, lip roll, dental arch and chin projection. Inspect blinks with squint and gaze up/down. Measure upper and lower lid pairs at inner, middle and outer thirds. Projected contact needs a side-view check for intersections.
- Track three upper and lower lip pairs at rest, seal, speech and smile plus curl. Compare center against adjacent points to find a sudden V or double peak. Inspect inner lip contact from below. Test jaw, corners and visemes independently before changing corrective shapes. A fully closed mouth need not reveal teeth.
- Recheck both sides and compare against the last accepted neutral face. Use blender-asset-validation only with its matching frozen report schema. Studio JSON uses a different format.

## Local usage

From this skill folder use an absolute trusted Blender executable and a saved local study copy. Example prefix in PowerShell follows. Append the arguments above after the double dash. Use fresh paths. Warn before expensive renders.

Set $Blender to the full path of your trusted Blender executable. Replace example filenames with your own paths.

```powershell
& $Blender -b --factory-startup --disable-autoexec "./Copy.blend" -t 2 --python-exit-code 1 --python ".\scripts\study.py" --
```

[Study library](../character-foundry/library/index.html) and [source records](../character-foundry/library/sources.json) are local. Consult the relevant plates only. Do not publish private study inputs or imply that these offline diagnostics establish in-game quality.
