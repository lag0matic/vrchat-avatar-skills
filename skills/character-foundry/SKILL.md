---
name: character-foundry
description: Design, sculpt, critique and test original 3D character bodies and faces from scratch in Blender for games, VR or avatars. Use for new character blockouts, likeness from approved concept art, anatomy refinement, expression design and deformation review.
---

# Character Foundry

Keep character identity, intended movement and the target viewing distance in view throughout. An original build starts with newly authored geometry. Use existing models as visual quality benchmarks only unless the brief explicitly allows a base. Preserve source provenance. Keep future characters independent of any production avatar or Unity game until integration is requested.

## Decide the next useful deliverable

- For concepts, establish the design and compare options before committing topology. For critique, inspect the supplied work and explain the largest visible problem with an actionable edit.
- For a new character establish style, build, important proportions, distinguishing facial traits, intended expressions, platform and deliverable from context. Ask only for choices that materially change the result. Use [form studies](references/form.md) to plan the sculpt.
- For a complete build, work through the checkpoints below. Save versioned native sources so a failed change is cheap to reverse. Continue through internal checks without requiring approval at every step. If the user wants to choose a look, present a small set of meaningful differences before expensive downstream work.

## Checkpoints

1. **Proportions.** Establish front, profile and three-quarter reference alignment. Block the skull, rib cage, pelvis, limbs, hands and feet. Compare solid silhouettes at thumbnail size. Fix balance and relative masses before adding density.
2. **Identity.** Make a hairless head study with real eye, eyelid and mouth depth. Compare the clay head in profile, front, three-quarter and from just below. Compare the full body without costume camouflage. Identify one specific failure, change the primary surface and repeat the same view. Save the strongest version.
3. **Connected surface.** Build clean transitions and planned deformation loops. Use the sculpt as a separate high source. Test a shoulder, seated hip and smile on a low-resolution cage before committing the whole topology. Read [motion and handoff](references/motion.md) for rig, shape and export decisions.
4. **Movement.** Exercise joint extremes and expression combinations. Use [the diagnostic guide](references/review.md) for reproducible clay, silhouette, surface, symmetry and pose evidence. Open the resulting images. Treat numbers as leads for visual inspection.
5. **Finish.** Author UVs and materials after the form holds up. Check a representative export in the intended runtime when in scope. Keep the source editable. Clearly separate what was modeled, evaluated in Blender, reimported and observed in the target.

When available use blender-sculpting for surface operations, blender-character-workflow for a second form checklist, blender-topology-and-retopology and blender-rigging-and-animation for production structure, blender-facial-shapekeys for expression channels, and blender-pbr-materials or blender-hardsurface-modeling for finish. Consult only what the task needs. Use the actual installed Blender API and trusted local files. Warn before heavy GPU work.

Return the useful artifact and a concise critique. Explain what changed, where remaining risk is visible and what evidence would resolve it. Keep sensitive or private sources local.

## Choose a focused studio

Choose only the relevant guide. Read [the local study library](library/index.html) or its [source index](library/sources.json) for aligned examples. Keep target art, topology choice and the runtime budget specific to the character.

- [Facial Studio](../facial-studio/SKILL.md) projects manually identified landmarks against an approved reference. Use anyone3d for local expression marks and blender-asset-validation for frozen comparison reports.
- [Anatomy Studio](../anatomy-studio/SKILL.md) compares sections and proportions at selected heights. Use the original pose diagnostic for strain and surface checks.
- [Material Studio](../material-studio/SKILL.md) renders six lighting studies and generates weave maps. Use blender-lighting-lookdev for turntables and blender-hair-grooming for guides or cards.
- [Garment Studio](../garment-studio/SKILL.md) creates stitch studies and pairs with blender-clothing for frame sampling. Confirm the intended fit before optimizing detail.
