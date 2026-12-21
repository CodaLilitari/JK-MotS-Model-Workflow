# Reviewing layered character animation

Use this when an exported limb crosses the chest, a prop enters the opposite arm, or a wrist spins between otherwise good poses. Red developed the whole-body and transition checks while comparing the same animation on different player rigs. One repair moved a held prop out of the chest and into the opposite forearm. Test the surrounding body and the transition again after every repair.

## Verify the live route

For a reported grip, idle or attack issue, identify one game, build, package hash, character, stance, camera and input. A working pose in the editor can still route to a different track in play.

1. Inspect the mounted archive with RED `sed_archive`. Give Blender-Sith `inspect_motion_routes` the archive path and exact COG member where supported. Keep the body KEY, first-person KEY and adapter names as candidate routes. A RED `sed_cog_run` result describes its simulation.
2. Launch the target build with the intended mod. Record the engine commit or version, binary hash, mounted archive hash and loaded map. Trigger the input and confirm that the action fired. Compare the effective model, active tracks and COG events with the candidate routes using the evidence available in that build. Report missing fields as unverified.
3. For a confirmed pose problem inspect the selected KEY with RED `sed_key_inspect`, then inspect the affected interval with Blender-Sith `audit_motion` and both hands against the solid prop in profile. Check the audit verdict separately from job success. Use `audit_track_slots` for evidence of an incompatible channel assignment. Keep the body, camera and equipped model matched to the failing case.
4. Check the same exported move at normal speed through the player camera. A correct input, selected track and outcome justify a bounded non-reproduction report. Broaden the check for shared assets or release coverage when warranted.

### Collect runtime evidence

- **In the game**, record one uninterrupted view of the selected character, stance and camera from idle through the input, action and recovery. Keep the input timing, visible response and any relevant log lines together. If the game cannot expose a KEY name, describe the visible motion and leave the track identity open.
- **With the optional [OpenJKDF2 MCP server](https://github.com/CodaLilitari/OpenJKDF2-MotS-Fixes/tree/main/tools/openjkdf2-mcp)**, check the live tool list and run `engine_doctor`. Record the kit revision. For single-player, use `session_start` with `puppet_trace` enabled. Use `session_input` to trigger the move and inspect `session_state` before and during it. Compare `puppetTracks` with the trace in `session_logs` to catch moves that finish between samples. Save the logs and captures before `session_stop`.
- **For a private multiplayer mod**, use local `network_start` with `transport` set to `gns` and `allow_live_relay` disabled. Match the package hash and map on both seats. Use `network_state` to compare each player's own state before and after `network_input`. Capture both views with `network_capture`. Save both sets of evidence before `network_stop`.

## Start with one playable case

Write down what the player should see at preparation, action and recovery. Use a time-coded performance reference and the ordinary player camera for this move. Mark when each palm should touch the prop, separate and return. For distinct character proportions, try a character-specific attachment or pose while preserving the source body shape. A move name alone gives little direction to an animator.

Start the comparison with one row. A single input can select a full-body KEY, a separate first-person hand KEY and an effect through different branches. Add rows for other characters, movement directions, stances, editions and games as their routes or rigs differ. Compare a working stock or mod action under the same conditions. Record shared slots explicitly when counting unique clips or comparing coverage.

| Game and mounted archive hash | Character, stance and input | Player camera | Resolved KEY, attachment and effect | Dispatch evidence | Visual evidence |
| --- | --- | --- | --- | --- | --- |
| Example target and hash | Test character, stance B, strafe right + primary | First person | Hand KEY and slot, hand model, effect path | Accepted input and fired event, or observed selection | Clip/time at greatest travel, effect on/off |

1. Import the packed character, attachment and exported KEY directly with Blender-Sith using the procedure below. Check the contact interval plus the frames just before and after it. Make a small image strip with the character, move, camera, asset revision and frame labels. Have another viewer check which hand carries the prop, the wrist and elbow silhouette, and whether a glove passes through the opposite cuff or torso. Keep the failing strip beside the corrected strip at the same scale and frames.
2. Run just that case in the game using its normal controls. Check the expected slot, the actor's actual player view and the moment the move was accepted. An idle view or an untriggered input leaves the action untested. A scripted inspection camera can diagnose a hidden mesh. Preserve a separate player-view observation for visibility. For a trail or other gated effect, compare enabled and disabled at peak travel, with a known working control. Record whether the toggle changes the effect in each camera.
3. Expand after the small case shows the intended motion. Record separately whether the resource exists in the archive, the dispatcher can select it, Blender played it and a player saw it in the target game. For a requested 60 fps clip, record duration and decoded frame timestamps and inspect *moving* frames for repeated images or a stalled game. Report actual capture cadence separately from authored KEY rate and video container rate.
4. If the same visible fault survives a revision, compare it against the saved strip and identify a test that would distinguish the next explanation. Repeated failures across characters warrant checking the shared base pose, dispatch, timing and hand transform before another set of per-character edits. When available evidence cannot distinguish the causes, save the smallest failing scene, inputs, observed frame and outstanding question for the next reviewer. Resume the broader capture or packaging run once the small case passes.

## Fit a performance to the target rigs

Choose footage, mocap or an authored clip that shows the action. Record the source, time range, coordinate axes, units and reuse terms. Mark the frames where the support hand takes hold, lets go and takes hold again. Mark the preparation, high point and return. Use those relationships to judge the adaptation. A measured wrist path alone does not determine finger closure or prop orientation.

Align the source and target rest poses. Measure each target’s actual shoulder–elbow–wrist chain through intermediate hierarchy nodes. Fit the two wrist paths together, preserve the performer’s elbow bend direction and solve the support palm against a point on the held model during its contact intervals. Follow the free hand separately during release. Bake the result to native KEY channels and preserve the game’s markers and layer boundaries. Retargeting research treats these relationships as constraints across time, especially where segment lengths differ. [Gleicher, *Retargeting Motion to New Characters*](https://graphics.cs.wisc.edu/Papers/1998/Gle98/) · [Epic’s IK chain and contact guide](https://dev.epicgames.com/documentation/en-us/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine)

## Preview the exported motion in Blender-Sith before gameplay capture

1. Import each target’s native 3DO and exported KEY into a scratch scene using the installed extension. In Blender’s Python environment, its `model.model3doImporter.import3do` returns the root object. Make it active before calling `key.keyImporter.importKey` on the active scene. Load the actual carried mesh with the game’s hand transform, grip adapter and orientation. Apply the stance, footwork and upper-body tracks in game time. Blender-Sith sets the scene FPS on KEY import. Resample layers with different rates onto one clock or apply a static base pose at its intended phase.
2. Assign contrasting viewport colors to the left arm, right arm and carried prop. Play the full action at its intended speed from the front and three-quarter view. In the 3D Viewport use **View → Viewport Render Animation** for a frame sequence. Step through the native frames around changes of direction and hand contact, including frames between the output samples of a 60 fps movie sourced from a 120 Hz KEY. Inspect the unlit, solid prop first, then check the effect in the game. [Blender viewport animation](https://docs.blender.org/manual/en/latest/editors/3dview/viewport_render.html)
3. Follow both ends of the prop. Put temporary markers at the grip and tip in the review scene, then calculate their motion paths at a step of one frame. Check the world-space shaft direction and its change across adjacent frames. A smooth wrist path can hide a sudden prop reversal. Measure distance from the support-hand surface to the grip during the intended hold. Inspect crossings and gaps as separate failures. Repeat this check after every recentering, rotation correction or collision pass. [Blender motion paths](https://docs.blender.org/manual/en/latest/animation/motion_paths.html)
4. Have an independent viewer inspect the moving silhouette, grip, release and recovery. Record the worst actor, view and frame, any open or rigid fingers, and the hash of the KEY that was viewed. A collision audit can pass while the elbow is held awkwardly or the prop turns back on itself. Studies of generated motion also find that conventional metrics can miss faults visible to viewers. [Wang et al., *Aligning Human Motion Generation with Human Perceptions*](https://arxiv.org/abs/2407.02272)

Use the active companion's `server_info` and tool list to discover its capabilities. The 1.4.0-coda.1 companion supplies `audit_model_key` and `lint_keys`. The matching checkout includes `python -m sith.motion` and MCP `audit_motion`. For a static inventory of a packed COG's body, first-person and puppet-mode calls, check for `python -m sith.motion_routes --help` or MCP `inspect_motion_routes`. For example, run `python -m sith.motion_routes path/to/mod.gob --member cog/weapon.cog` with the actual archive and member. Inspect runtime expressions, then trigger the input and confirm what played. The extension's native importers can be used directly in Blender.

## Reconstruct the movement the game plays

1. Resolve the character, its active geoset, the model carried at its hand, and the actual KEYs from the proposed game archive. Trace the weapon or actor COG and PUP for the active layers, their start times, FPS, priorities, weights, fades and stop timers. A KEY with 120 FPS reaches frame 12 at 0.10 seconds.
2. Measure that character in its own stand pose. Check each model with distinct proportions, joint rests or grip adapters. Model hierarchy, pivots and accessory ownership can differ even when the models accept the same KEY. The shoulder-to-torso seam or neck inside the head may already overlap at rest.
3. Layer the stand, any concurrent lower-body or stepping KEY, and the action in the order and timing the game uses. Include wind-up, strike, recovery, interrupted actions and the first and last playable frames of transitions. Use the stance's actual looping phases when it can start a fade at any time.
4. Test the hilt against the chest, head, thighs and opposite arm. Test both arms against each other in both directions, including upper arms near the shoulder, and compare each foot with the standing floor. For a two-handed action preserve the intended contact between hands and grip. Measure the distance and orientation between the two gripping hands over time. A low collision score can coexist with a hand that has let go.
5. Inspect the worst time from frontal and three-quarter views, then compare the same character, camera, layer timing and frame before and after the change. If the pose is still wrong, test one change to the affected joint, attachment or native Euler representation on the original failing case. Once that case passes, rerun the affected characters, cameras and transitions. Store the first failing example as a regression case.

## Check the waist and shoulder as articulated joints

Mark the waist crest on both the torso and pelvis. Measure their vertical separation and sideways displacement in the stock standing pose, then through the entire action with its actual lower-body layers. Test each thigh against the torso and waist cuff separately. Deep contact and an open gap require different repairs. Two intact feet on the floor tell you little about the belt. Check a frontal and side view at maximum displacement. Keep the model's scale conversion with the result.

First compare each exported torso translation with the source stance. If the height is right but the belt slides sideways as the character leans, inspect the rotation pivot relative to the authored belt. A corrected pivot can preserve the bind transforms and stock standing frame by compensating the surrounding hierarchy. Verify those transforms numerically and repeat the full action set on each affected rig. Different characters can share a KEY and need different adapters.

## Diagnose a visible seam without changing the silhouette

Compare the same pose and camera under full lighting and texture colour alone. Use a face-ID render or a mesh selection to identify the visible polygons. At a rigid shoulder joint the streak may cross both the moving arm lip and the stationary torso lid. Include split outer faces when tracing the rings. Repair the damaged faces using the intact sleeve's measured texture density. Compare the healthy front of the sleeve as well as the original failing angle. A dark line that survives unlit rendering deserves its own UV, material and open-edge inspection even when lighting makes it much stronger.

For FBX, inspect front/back face visibility and normals on both sides of a material or rigid-piece boundary before moving geometry. Matched normals can remove a dark wedge while an actual lip still casts a narrow shadow. With a fixed-shape requirement, keep the native vertex positions, topology, skin weights and rest transforms. Re-import the **exported** FBX, check those invariants and the embedded texture pixels, and repeat the paired renders. Identify any residual physical self-shadow in the handoff.

## Run the repeatable check

The Blender-Sith fork supplies `python -m sith.motion` in its 1.4.0 source. Check `python -m sith.motion --help` from the selected checkout to establish availability. The 1.3.0-coda.1 installer predates this command. Follow the fork's [motion job reference](https://github.com/CodaLilitari/blender-sith/blob/v1.4.0-coda.1/docs/audits/motion.md) for model paths, joint groups, attachment transforms, baseline layers and project limits. RED's [model authoring skill](https://github.com/CodaLilitari/RED/blob/red/main/docs/agent_skills/red-model-authoring/SKILL.md) covers native Model Studio playback, KEY rows and placing a model in a level.

The companion in [Blender-Sith 1.4.0](https://github.com/CodaLilitari/blender-sith/blob/v1.4.0-coda.1/docs/MCP.md) also provides a read-only MCP tool named `audit_motion`. Inspect the connected server's tool list. Supply an approved model path and the exact KEYs, then inspect `audit.motion.status` with the thresholds and coverage. A saved client configuration alone does not establish that the running client has loaded the server.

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

