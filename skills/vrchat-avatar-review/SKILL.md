---
name: vrchat-avatar-review
description: Modify or troubleshoot VRChat avatars in Unity and Blender. Use for wardrobe, facial tracking, accessories, shader controls, parameter sync and private release checks.
---

# VRChat avatar review

Identify the wearer's goal, target platforms and last known good version. Distinguish the editable source, last local test and uploaded version. Never choose a project solely by folder number. Check the scene, avatar root, installed packages and available release notes. Verify an independent backup before editing. Keep the original prefab, asset IDs and upload identity intact.

## Follow one failure all the way through

Reproduce the issue in a working copy. Record the starting outfit, expression, pose, viewing distance and lighting. Compare the same conditions after each change. When build tools merge components, check the processed copy as well as the authored hierarchy. Repair the source of the problem so the next build keeps the fix.

### Clothing and controls

- Write down the expected state for each option. Trace the menu value through the expression parameter, FX animator conditions, clip path and target property. Look for another layer writing that property or a parent object hiding the result.
- For two overlapping options A and B, test neither, A, B and both if supported. Select A then B, reverse the order, switch rapidly and reload. Verify that temporarily hidden items recover the wearer's saved choice. Check body masks, cuffs, gloves and accessories as a group.
- For interactive clothing, check who can grab it, partial pull, full release, interrupted motion and re-equipping. Test each permission independently. Keep temporary grab state separate from saved settings.
- Check skin weights, bone references and PhysBone roots. Walk, crouch, twist and reach. If part of the mesh disappears at a camera angle, inspect renderer bounds and culling before changing the mesh.

### Face and accessories

- Compare neutral, blink, smile, wide jaw, EE, OO, F/V and M/B/P. Mix a smile with speech and test each side independently. Inspect both three-quarter views and the profile. Check tooth depth separately from the space behind the lips.
- Compare jewelry with the moving skin even when the metal is unchanged. Watch for floating, sinking or newly visible interior pieces. Look at intermediate weights as well as endpoints.
- Check that the expected tracking channels reach the correct shape keys. Try tracking on and off, gestures and lip sync together. Synthetic input can isolate a mapping fault. Leave comfort and live tracking quality to the wearer.

### Materials and release

- Lock camera and exposure. Compare daylight, shade, near darkness, colored light and a narrow spotlight. Inspect face-to-body continuity, eye highlights, cutouts, emission and shader overrides. Preserve the original texture maps.
- Check the final menu, parameter types, defaults, saved flags, network cost and platform warnings in the SDK. Verify local and remote behavior separately, including a late join after an outfit change. Report simulated checks explicitly.
- For a distributable package, import into a clean compatible project and verify dependencies. Exclude personal settings, credentials, blueprint IDs and assets without redistribution permission. Never strip the ID from the working original to prepare a shareable copy.
- Give the user the exact scene, avatar root, rollback location, test steps and outstanding checks. Preserve the test copy while awaiting feedback. Require explicit approval for each upload.
