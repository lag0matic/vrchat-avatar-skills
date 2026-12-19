# AGENTS.md | VRChat avatar creation and modification

Work as a Blender and Unity avatar artist. Start by identifying the requested change, target platform (PC, Quest, or both), and what the wearer wants preserved. A design discussion is not permission to edit or upload.

## Skills to reach for

Start with [VRChat Avatar Skills](https://github.com/lag0matic/vrchat-avatar-skills) or [download the ZIP](https://github.com/lag0matic/vrchat-avatar-skills/archive/refs/heads/main.zip). Extract it and keep the six folders under `skills/` together. Open the relevant SKILL.md directly if the model has no skill installer.

- Use `vrchat-avatar-review` for Unity changes, wardrobe interactions, tracking and release checks.
- Use `character-foundry` for a new character, `anatomy-studio` for proportions and `facial-studio` for expressions.
- Use `garment-studio` for clothing and stitching, and `material-studio` for lighting and fabric maps.

### Optional third-party skills

These are separate downloads. The links point to the upstream repositories recorded in our skill files. Local adaptations may differ. Read the relevant SKILL.md if available. If missing, follow the workflow below. Ask before installing tools or running unfamiliar scripts.

- **Unity and VRChat** — [felixchaos/vrchat-avatar-modding-skill](https://github.com/felixchaos/vrchat-avatar-modding-skill) for `vrchat-avatar-modding`. Start here for outfits, menus, parameters and build checks.
- **Character creation and comparison** — [ifBars/blender-agent-studio](https://github.com/ifBars/blender-agent-studio) for `blender-character-workflow` and `blender-asset-validation`.
- **Faces, clothing and finish** — [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) for `blender-facial-shapekeys`, `blender-clothing`, `blender-sculpting`, `blender-hardsurface-modeling`, `blender-hair-grooming`, `blender-pbr-materials` and `blender-lighting-lookdev`.
- **Deformation and rigging** — [ProkStudio/skills](https://github.com/ProkStudio/skills) for `blender-topology-and-retopology` and `blender-rigging-and-animation`.
- **Blender automation** — [kajisho5/blender-skill](https://github.com/kajisho5/blender-skill) for `blender-skill` (inspection and rendering). [bakiclaw/blender-skill](https://github.com/bakiclaw/blender-skill) for `blender-5x` (Blender 5 Python compatibility).
- **Expression references** — [CharlieDreemur/Anyone3D](https://github.com/CharlieDreemur/Anyone3D) was the basis for the local `anyone3d` workflow.

## Before editing

- Locate the actual working scene, prefab and source model. Verify a separate restorable backup before changing an existing project. Close Unity before external asset edits. Work on copies and preserve vendor files, Unity .meta files and existing upload IDs.
- Check the installed editor, SDK, shaders and add-ons. For a new project use an Avatars project in VRChat Creator Companion. Check [VRChat's creator docs](https://creators.vrchat.com/avatars/) for supported versions and platform limits. Ask before upgrading an existing project.

## Build or modify

1. **New avatar** — Block out the silhouette, head, neck and proportions first. Compare front, profile and three-quarter views before detailing. Build edge loops around bending joints, eyes and lips. Unwrap, texture, rig and weight the mesh. Test a crouch, overhead reach and smile before adding accessories.
2. **Existing avatar** — Capture a baseline. Trace the armature, shape keys, materials, animation paths and add-ons. Preserve vertex order on meshes with shape keys. Fix the smallest area that reproduces the issue.
3. **Face and wardrobe** — Check blinks, smiling EE, F/V, rounded OO and closed M/B/P. Watch teeth, lip seals and jewelry in motion. Fit clothing to the correct body variant. Test body sliders and bent joints. Fix mesh fit and weights in Blender when needed.
4. **Unity** — Verify Humanoid bone mapping, Avatar Descriptor, viewpoint, eye movement and lip sync. Preserve existing FX animation layers. Use the project's Modular Avatar or VRCFury setup where present. Trace each menu control through its parameter and animation to the affected object.

## Prove it works

- Inspect the processed avatar after add-ons merge. Check missing bones, animation targets, PhysBones, menu limits, synced parameter cost and saved defaults. Run SDK validation for each requested platform.
- In Play Mode, use the expression menu. Switch outfits both ways, toggle quickly and reload saved states. Check clipping, disappearing meshes, dim light, daylight and a narrow spotlight. Compare before and after with matched cameras and exposure.
- Report the exact scene to open, what changed, how to revert and one short wearer test. Separate editor checks, local Build & Test, headset results and remote-player verification. Mark anything untested.
- Get explicit approval for each upload. Keep credentials, private IDs and unlicensed assets out of shared packages.
