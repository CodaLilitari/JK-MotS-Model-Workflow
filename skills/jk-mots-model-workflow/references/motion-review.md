# Reviewing layered character animation

Use this when an exported limb crosses the chest, a prop enters the opposite arm, or a wrist spins between otherwise good poses. Red developed the whole-body and transition checks while comparing the same animation on different player rigs. One repair moved a held prop out of the chest and into the opposite forearm. Test the surrounding body and the transition again after every repair.

## Reconstruct the movement the game plays

1. Resolve the character, its active geoset, the model carried at its hand, and the actual KEYs from the proposed game archive. Trace the weapon or actor COG and PUP for the active layers, their start times, FPS, priorities, weights, fades and stop timers. A KEY with 120 FPS reaches frame 12 at 0.10 seconds.
2. Measure that character in its own stand pose. Check each model with distinct proportions, joint rests or grip adapters. Model hierarchy, pivots and accessory ownership can differ even when the models accept the same KEY. The shoulder-to-torso seam or neck inside the head may already overlap at rest.
3. Layer the stand, any concurrent lower-body or stepping KEY, and the action in the order and timing the game uses. Include wind-up, strike, recovery, interrupted actions and the first and last playable frames of transitions. Use the stance's actual looping phases when it can start a fade at any time.
4. Test the hilt against the chest, head, thighs and opposite arm. Test both arms against each other in both directions, including upper arms near the shoulder, and compare each foot with the standing floor. For a two-handed action preserve the intended contact between hands and grip. Measure the distance and orientation between the two gripping hands over time. A low collision score can coexist with a hand that has let go.
5. Inspect the worst time from frontal and three-quarter views, then compare the same character, camera, layer timing and frame before and after the change. If the pose is still wrong, adjust the affected joint, attachment or native Euler representation and run the complete matrix again. Store the first failing example as a regression case.

## Check the waist and shoulder as articulated joints

Mark the waist crest on both the torso and pelvis. Measure their vertical separation and sideways displacement in the stock standing pose, then through the entire action with its actual lower-body layers. Test each thigh against the torso and waist cuff separately. Deep contact and an open gap require different repairs. Two intact feet on the floor tell you little about the belt. Check a frontal and side view at maximum displacement. Keep the model's scale conversion with the result.

First compare each exported torso translation with the source stance. If the height is right but the belt slides sideways as the character leans, inspect the rotation pivot relative to the authored belt. A corrected pivot can preserve the bind transforms and stock standing frame by compensating the surrounding hierarchy. Verify those transforms numerically and repeat the full action set on each affected rig. Different characters can share a KEY and need different adapters.

## Diagnose a visible seam without changing the silhouette

Compare the same pose and camera under full lighting and texture colour alone. Use a face-ID render or a mesh selection to identify the visible polygons. At a rigid shoulder joint the streak may cross both the moving arm lip and the stationary torso lid. Include split outer faces when tracing the rings. Repair the damaged faces using the intact sleeve's measured texture density. Compare the healthy front of the sleeve as well as the original failing angle. A dark line that survives unlit rendering deserves its own UV, material and open-edge inspection even when lighting makes it much stronger.

For FBX, inspect front/back face visibility and normals on both sides of a material or rigid-piece boundary before moving geometry. Matched normals can remove a dark wedge while an actual lip still casts a narrow shadow. With a fixed-shape requirement, keep the native vertex positions, topology, skin weights and rest transforms. Re-import the **exported** FBX, check those invariants and the embedded texture pixels, and repeat the paired renders. Identify any residual physical self-shadow in the handoff.

## Run the repeatable check

The Blender-Sith fork supplies `python -m sith.motion` in its motion-authoring source. Check `python -m sith.motion --help` from the selected checkout to establish availability. The 1.3.0-coda.1 installer predates this command. Follow the fork's [motion job reference](https://github.com/CodaLilitari/blender-sith/blob/deb4edf632456b4ad01b25644e27aff301104bcb/docs/audits/motion.md) for model paths, joint groups, attachment transforms, baseline layers and project limits. RED's [model authoring skill](https://github.com/CodaLilitari/RED/blob/red/main/docs/agent_skills/red-model-authoring/SKILL.md) covers native Model Studio playback, KEY rows and placing a model in a level.

The companion on the [motion-authoring pull request](https://github.com/CodaLilitari/blender-sith/pull/2) also provides a read-only MCP tool named `audit_motion`. Inspect the connected server's tool list. Supply an approved model path and the exact KEYs, then inspect `audit.motion.status` with the thresholds and coverage. A saved client configuration alone does not establish that the running client has loaded the server.

Give each character/action case a `body` job and each played transition a `whirl` job. Specify limits based on the character's standing contact and the project's review criteria. Restrict intentional overlaps precisely, such as the hand on a two-hand grip. Include a known-bad animation and check that the selected limits flag the expected pair or joint before relying on a clean run. Use a separate negative-control run so the known failure stays out of the candidate's pass result.

Make a small manifest beside the job files. These sample filenames refer to the jobs you prepare for your project.

```json
{"cases":{"player A / recovery":"actor-a-recovery.json","player B / recovery":"actor-b-recovery.json","ready to action":"draw-transition.json"}}
```

From the skill directory run the following, substituting your paths. The Python environment needs the fork's audit dependencies.

```text
python scripts/check_motion_set.py cases.json --fork PATH_TO_BLENDER_SITH > motion-report.json
```

Exit 0 means all named audits ran within their supplied limits. Exit 1 means a case needs attention, including missing coverage. Exit 2 identifies a malformed manifest or setup error. The JSON retains each report, the job hash, and the failing pair, model or frame where reported. Use a new report filename for a revision you want to keep. A collaborator reviewing a fix should receive the exported file hashes, original failing report, revised report, and matched images.

## Verify the delivered asset

Reopen the exact GOB or GOO, read its KEY back and repeat the checks on those bytes. Test in each target engine and renderer the project supports. Record which checks used exported geometry, a private game fixture, normal controls or a multiplayer peer. For a model placed in a level, hand the RED author the model and KEY names, intended rest and action, floor position, any collision/clearance envelope and the reproducible worst pose. Keep target-specific gameplay verification visible in the handoff.

