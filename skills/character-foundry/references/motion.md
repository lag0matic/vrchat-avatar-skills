# Deformation and handoff

## Before detail

Keep a separate high sculpt and editable deformation cage. Favor loops that track eyelids, mouth, jaw, shoulder socket and hip crease. Keep crowded poles away from folding edges. Check surface density at a bent joint before adding support loops globally. Preserve intentional hard edges. Re-evaluate normals after mirroring and export. Freeze vertex order before building shape keys. Keep separate rollback copies before remeshing, applying modifiers or changing the rest pose.

## Motion studies

Use actual rig axes and plausible ranges. Start with isolated movements and then combine them. Compare both sides at rest, halfway and full travel. Include one transition through a troublesome position.

| Region | Study | Inspect |
|---|---|---|
| Shoulder | Reach forward, lateral lift, overhead and twist | Clavicle travel, armpit inversion, shoulder volume |
| Arm and hand | Elbow bend, forearm roll, wrist flex, fist, pinch | Wrist collapse, finger webbing, fingertip contact |
| Hip | Walk, chair sit, crouch, spread and crossed legs | Inner seam, hip volume, seat, waistband gap |
| Leg and foot | Knee bend, ankle roll, toe bend, planted foot | Knee compression, calf contact, heel and sole alignment |
| Eyes | Blink with squint and up/down gaze, asymmetric wink | Globe intersections, lid seal, unwanted pupil changes |
| Mouth | Smile with jaw opening, upper curl and talking shapes, lip seal | Centerline spikes, corner stretch, teeth and tongue clearance |

Identify the source of movement first. A rig controller, constraint, driver and shape can all contribute. Compare raw key deltas, evaluated vertices and the final driven result. Test left and right independently. A shape channel with a plausible name can be empty. A few stray moving vertices can also give a false pass. Check stationary regions. If two good individual keys produce a bad combination, inspect additive overlap and use a bounded corrective only if the destination can reproduce it.

## Finish and export

Check UV stretch on moving areas, bake cage misses, seam padding and tangent-space normal orientation. Evaluate flat color, clay and final material separately. Test under neutral and contrasting light. Hair needs directional flow and readable masses at distance. Keep mechanics recessed inside moving clearances. Preserve a simple silhouette before adding trim.

Use a fresh export path. Reimport into a disposable scene and compare dimensions, forward direction, skeleton hierarchy, bind pose, shape names and nonzero deltas, UVs, material assignments and a representative pose. Inspect the evaluated triangle count and texture footprint against the actual target. For Unity test the import settings, animation and target shaders. For VRChat separately check the processed avatar and expressions when requested. An offline test cannot establish device performance, live tracking or remote appearance.
