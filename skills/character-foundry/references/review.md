# Local diagnostic sheets

Run scripts/review.py in a separate background Blender process on a trusted saved copy. It reads named meshes as evaluated on the current frame, including modifiers, and creates a new output folder. It never saves the scene. No add-on, network service or GPU render is needed. Use a modest cage first. Dense meshes can consume substantial CPU and memory. Do not use background loading as a sandbox for unknown files.

Example in PowerShell from the skill folder. Substitute a trusted Blender path, exact object names and fresh paths. Remove optional arguments that do not apply.

Set $Blender to the full path of your trusted Blender executable. Replace example filenames with your own paths.

```powershell
& $Blender -b --factory-startup --disable-autoexec "./Head.blend" --python-exit-code 1 --python ".\scripts\review.py" -- --mesh Head --mesh Eyes --out "./Review01" --mirror-x 0 --size 240 --poses "./poses.json"
```

Use a neutral, unanimated starting frame, world Z up and face toward negative Y. Include only the meshes being assessed. Test a head separately for useful resolution. If the head is welded to the body use an isolated study copy for close-ups. No poses file is required for a baseline. Set the optional mirror plane in world X units only for a deliberately symmetric target. Size is per view, 64 to 640 pixels.

## Pose input

Supply a UTF-8 JSON array with up to 24 independent cases. These names illustrate the format. Inspect the actual mesh keys and rig before substituting values.

```json
[
  {"name":"half smile","keys":{"Head":{"Smile.L":0.5,"Smile.R":0.5}}},
  {"name":"smile plus curl","keys":{"Head":{"Smile.L":0.5,"Smile.R":0.5,"UpperCurl":0.65}}},
  {"name":"elbow study","bones":{"Rig":{"Forearm.L":[60,0,0]}}}
]
```

Keys are absolute slider values on selected objects. Rotations are XYZ degrees appended to the loaded bone basis. Confirm which axis bends the joint. Each case resets to the loaded state. Constraints, drivers, animation and disabled script execution can change the result. The report records requests and evaluated movement, not proof of a particular bone angle. Inspect visible poses. Topology-changing poses fail correspondence checks. A partial folder without report.json is incomplete.

## Read the output

Open 00.png and compare the numbered sheets in JSON order. Columns are front, oblique, side and back, with framing fixed to the baseline. Rows show synthetic clay shading, solid silhouette and a surface diagnostic. Orange adds projected area and cyan removes it relative to the baseline. The bottom row warms as adjacent vertex normals change direction, saturating at 45 degrees. This depends on mesh density and includes intentional edges. It is a curvature proxy, not a defect classification or a final material render.

Inspect report.json for possible cropping, no-motion warnings, displacement and the largest edge-length changes with world positions. A ratio of 1 preserves length. Check both stretching and collapse. Indices refer to the combined evaluated meshes in argument order. Reflection distances measure nearest mirrored vertices, so differing tessellation or nearby parts can mislead. Use a single mesh for precise checks. Compare like-for-like studies and inspect regions directly. The tool does not certify anatomy, likeness, self-intersections or cloth clearance.
