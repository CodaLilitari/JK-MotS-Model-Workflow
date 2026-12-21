# More than 64 animated nodes, and triangles stretched between bones

Use this when a native character needs more animated nodes than one puppet allows, or when a skinned
source stretches triangles between bones (deploying shells, hinged plates, sleeves pulled across a joint)
and rigid JK nodes leave fins or gaps. Both methods come from Red's FoC Droideka port of November 30,
2026. They need no engine patch. The candidate files were private review artifacts; this reference shares
the method and its measurements, not the model.

## Decide which problem you have

| Symptom in the native model | Likely cause | Route |
| --- | --- | --- |
| A panel tears away from one side or opens a gap only during a transition | Triangles whose corners follow different bones in the source | Stretch bands on blend nodes |
| Bands help, but the worst ones still stripe or need more nodes than remain | 64 animated nodes per puppet | A companion model for the extra nodes |
| A stock-rig character needs a few extra parts | Spare node slots usually suffice | Neither; follow the [compatibility notes](compatibility.md) |

Find the stretch triangles first: compare each triangle's corners' bones in the source. A hard-skinned source
(one bone per vertex, as in the Empire at War models) shows them directly; with weights, use each vertex's
dominant bone or split the triangle.

## The engine rules that matter

- One puppet drives node numbers 0 to 63: `rdPuppetTrack.aCurKfNodeEntryNums[64]`. Retail clears one entry
  per hierarchy node without a bound, so a 67th node overwrites the playing track's KEY pointer. Keep each
  animated model within 64 nodes (the Blender-Sith budget audit enforces it).
- The limit is per puppet, not per actor. Any thing whose template has `puppet=` gets its own puppet, even a
  `type=cog` prop; a PUP with only `joints` / `end` is enough.
- `CreateThing(template, body)` takes the body's orientation; `AttachThingToThingEx(part, body, 0x8)` keeps it
  placed on the body. It turns with the body only when the body turns through physics
  (`sithCollision_RotateThing`); `SetThingLook` and the AI's own turning leave it as it was. Two KEYs started in
  one COG call run on the same clock.
- A 3DO node is rigid, but its KEY track may change every frame. That is what makes a band follow a stretch.

The source citations are in the Blender-Sith module docstrings named below and in the
[Droideka case](https://github.com/CodaLilitari/JK-MotS-Model-Workflow/blob/main/docs/research/2026-11-30-droideka-companion-model.md).

## Stretch bands on blend nodes

1. Cut each two-bone stretch triangle into a few bands across the stretch (barycentric weight on the first
   bone's corners from 1 to 0). A thin band moves almost rigidly.
2. Give each band a node and fit it to the band's source motion at every frame (least-squares rigid fit).
   Let neighbouring triangles of one bone pair share a node where the fit stays good.
3. Spend the node budget on the worst band first. More bands per triangle beat more shared nodes until a pair
   levels off; then more nodes stop helping.
4. Where the source stretches a panel several times its length, rigid bands pull apart into stripes. Let each
   band reach under its neighbours by half its largest stretch beyond 1, at least a quarter of its width
   (telescoping plates). This trades a small surface error at the reaches for a closed surface.
5. Three-bone triangles: an 8 x 8 grid gathered into six groups, a node each.
6. Put each node's origin at the centre of its band and its rest rotation at the inverse of its mean rotation
   relative to its parent. Hang blend nodes from the rolling or nearest shared node, not the root. Their KEY
   angles then stay small and away from pitch +-90, and JK's linear interpolation of pitch/yaw/roll between
   entries stays close to the true rotation.

In the Blender-Sith `red/companion-models-20261221` proposal, `sith.model.stretchBands` provides
`stretchFaces`, `bandLimits`, `bandPolygon`, `bandStretch`, `telescopeReach`, `triangleGrid`, `groupCells`,
`fitRigid`, `restFrame`, `pyrFromMatrix`, `halfFrameDrift` and `allocateBands`.

Measure stretch along both edges that join different bones. Preserve the source winding when
cutting the bands. For adjacent bands without deliberate overlap, assign faces with constant
weight on a shared boundary to just one band. Check a moving frame for slits or doubled surfaces.

### Weighted (soft-skinned) sources

The dominant-bone rule finds the stretch triangles, but not every triangle that moves. With weights, a triangle whose
three corners share one dominant bone can still be pulled by the others.

- **Find them:** ride every triangle on its dominant bone and measure each corner against the source at every frame;
  band the ones past your tolerance (0.001 JKU on the SWGOH Droideka) with the stretch triangles.
- **Band by weight share:** cut by each corner's share of the triangle's two strongest bones,
  `w[A] / (w[A] + w[B])`, interpolated over the triangle (`weightShares`, `weightBandPolygon`). Hard corners give
  0 and 1, which is the band rule above.
- **Cap the bands per pair** (`allocateBands(..., maxBands=6)`). A pair that does not improve with more bands, such as
  a sliding piston, otherwise takes the whole budget.

### Clean Euler tracks and mesh limits

- **Euler-safe frames:** choose each node's rest rotation among the 24 axis turns of the mean-centred frame: the one
  whose KEY pitch stays smallest over every frame (`eulerSafeRotation`). Choose parents first. A rolling part then
  turns in yaw or roll, which JK interpolates through any angle. Pitch folds at +-90 degrees.
- **Mesh limits:** a mesh holds at most 512 vertices, 768 texture vertices and 512 faces (`rdModel3_Load`). Split a
  bigger part along its main axis (`chunkTriangles`; pass `textureKeys` so that texture vertices are counted too) and
  carry the rest on overflow nodes: children of the part's node with the same frame and an identity track. They count
  against the 64 nodes. Run the fork's budget audit on the finished part either way. An overflow node raises the
  node count, so the KEYs the model plays must declare at least as many `JOINTS`: `padKeyFilesJoints64` in
  Blender-Sith pads a folder of text KEYs to `JOINTS 64` without touching a track.

### Clips from Unity bundles

Galaxy of Heroes ships each character's clips inside its prefab bundle; an extraction that skips clips does not
mean there are none. `sith.key.unityClip` reads Mecanim clips (streamed cubic segments, dense rows, constants,
CRC-32 path bindings). Before trusting a clip:

- the bindings' curve count must equal the clip's;
- most constant positions must equal the rest pose;
- loops must close.

Galaxy of Heroes binds below the Animator's `Scaler` child, not the Animator itself. Cut transitions out of longer
actions (the Droideka's deploy and undeploy sit inside its special attack) and take out their horizontal travel so they
play in place.

## Companion models

Split the nodes between a body and one or more companions. Each companion carries copies of the shared
ancestors its nodes hang from (meshless rows driven by the same KEY tracks, entry for entry), so every node
poses exactly where the whole model would put it. Keep the shared chain short: the Droideka's companion carries
only the root and the rolling node.

In the level: add the companion's template (`type=cog`, `model3d=`, `puppet=`, `collide=0`, `move=none`),
raise the `World templates` and, if full, `World puppets` counts, list the PUP, and attach the COG to the body
thing. The COG creates and attaches each companion at startup and plays every action on the body and all
companions in one call (`SendMessageEx(cog, user0, action, priority, flags, 0)`). Keep KEY markers in the body's
KEYs only; a companion would raise them again. For an enemy driven by an AI class, see the next section.

Blender-Sith: `sith.model.companionModel` has `splitCompanions`, `companionPup`, `companionTemplate` and
`companionCog`; `sith.audit.hierarchylinks.auditHierarchyLinks` checks the child/sibling links the engine walks
(MCP tool `audit_hierarchy_links` on branch `red/companion-models-20261221`).
For examples, see `docs/companion-models.md` in the matching Blender-Sith checkout.
Check each exported hierarchy for a single root at index 0 and valid stored links, including
leaf and terminal entries. Verify each puppet and both KEYs in motion after splitting the model.

## As an NPC

The Droideka ran as an enemy with a template, an AI class and a class COG (Red, 2026-11-30). What it took:

- **The class COG plays every KEY**, on the body and the companion in one call, chosen from its own state
  (rolling, deploying, deployed, firing, undeploying). Both PUPs have no modes, so the engine never starts a KEY
  on one model alone; the AI class has no fire instinct, so the COG fires.
- **The class COG turns both models** with the same `SetThingLook` vector. The template's `maxrotthrust=0` keeps
  the AI from turning the body on its own (the AI writes the orientation, which leaves the companion behind).
- **Standing still means two AI modes**: 0x2000 stops the instincts; clear 0x1 as well, or `sithAI_Tick` keeps
  moving the actor.
- **The companion runs the clock.** Name the class COG in both templates; the level then holds two instances,
  and the companion's pulse and timer drive the droid. A level COG that names a thing without `nolink` receives
  that thing's pulses and timers, so a clock on the body would reach the level's own scripts.
- **Nested messages share the instance.** A message caused by a verb inside a handler (a bolt hitting another
  droid, an explosion) runs at once in the same COG instance and overwrites its symbols. Store the state and set
  the next timer before such verbs; give firing and dying code their own variables; explode last.
- **State in user data as bit fields**, read back with `&`: COG arithmetic is floating point and an assignment
  keeps the value's type, so a division does not truncate.
- **Level counts.** `World cogs` holds placed COGs plus one instance per template that names a COG, and JED writes
  the exact sum: raise it by one per new class-COG template, or the class COG is silently absent
  (`GetThingClassCog` returns -1). Raise `World scripts` for the new script if that list is full.
- **Stand it on the floor.** An actor stands at `max(insert offset z, size + 0.005)` above the floor; actors ignore
  `movesize`. Raise the insert offset to that height and lower the root and its KEY entries by the same amount in
  every model of the actor (Blender-Sith `sith.model.actorStance.raiseOrigin`).

## Check before calling it done

- Every part: hierarchy links consistent, budget within limits, KEY headers consistent with the part.
- Pose the parts and the source model with the same KEYs: every node's frame must match.
- Read the geometry back through the native parsers and compare every corner with the source at every frame;
  report the plain triangles (must stay exact) separately from bands and three-bone pieces.
- Measure JK's half-frame interpolation error of the blend tracks against the original bone tracks'.
- Look at the stretched panels from the side where they open (for the Droideka, from behind at the end of
  deploy), not only from the default camera.

## Test it in the game

OpenJKDF2's Linux agent workspace (CodaLilitari/OpenJKDF2-MotS-Fixes `main`, built with
`-DOPENJKDF2_AGENT_HOOKS=ON`) can load a lineup scene and capture the real view. What the Droideka run needed:

- Put the scene's JKL, COG and held KEYs in a GOB in the startup folder. On that Linux build a loose `jkl\`
  folder in the game folder hides `static.jkl` and the level start crashes.
- Press Enter once on the loading screen of a multiplayer map started with `-sp`.
- Wait on the game clock from `state`, not on COG prints in the log (stdout arrives in blocks).
- Set `Window_isFullscreen` in the session's `registry.json` and run a window manager on the Xvfb display, or
  the view stays 640 x 480.
- Compare three variants in the same scene: the previous selection, the candidate, and the candidate's body
  alone. Pixels the companion adds must lie on openings of the body alone, never elsewhere; held frames must
  be stable; live frames must have no separate pieces.

For an NPC, play it against Kyle in a real level and let a test COG drive the scene:

- Fix the view on a ghost with `SetCameraFocus(0, ghost)` and give Kyle actor flag 0x800000; otherwise OpenJKDF2
  turns to its orbiting idle camera after 30 s without input.
- Declare the NPCs in the test COG with `nolink`, or their pulses and timers run its handlers.
- Teleport Kyle out of sight and back to test losing and finding him; kill with `DamageThing` of each damage type
  in each state you care about; heal Kyle on a timer and read his shields (`GetInv(player, 60)`), which take bolt
  damage before his health.
- Trace with `jkStringOutput(-3, -1)`: the text reaches `engine.stdout.log`. Print the companion's distance from
  the body and the dot product of their look vectors every half second.

Software OpenGL and OpenJKDF2 runs are evidence of loading, drawing and behaviour, not retail acceptance. Run the
original executable before claiming it.

## What the Droideka measured

| | Worst corner, JKU (238 frames) |
| --- | ---: |
| Stretch triangles on single bones (37 nodes) | 0.0357 |
| One model, 41 blend nodes (64 nodes) | 0.0150 |
| Body and companion, 103 blend nodes | 0.0081 (0.0162 at the telescoping reaches) |

Plain triangles stayed exact throughout. In 75 OpenJKDF2 runs in both MAT editions the companion stayed on the
body; thin stripes remained where the source stretches the neck panel 4.3 times. As an NPC against Kyle in
JK1MP `m2.jkl`, both editions, every droid went through every state and the companion stayed at 0.000000 JKU
from the body with identical look vectors in all 268 traced samples.

The Galaxy of Heroes Droideka is soft-skinned: 41 bones, 309 soft vertices, 188 stretch triangles. 310 more
triangles left the source by up to 0.020 JKU on their dominant bones. Banded by weight share, it used 60 blend nodes
and 4 overflow nodes (106 nodes: body 64, companion 58):

- worst corner 0.0105 JKU over 297 frames of seven actions (0.0031 in idle);
- largest KEY pitch 53.2 degrees.

As an NPC with the FoC COG renamed (stand height 0.075 for size 0.07), it went through every state against Kyle in
both editions in OpenJKDF2, with the companion at 0.000000 JKU in all 268 traced samples. Details and hashes:
[Droideka case](https://github.com/CodaLilitari/JK-MotS-Model-Workflow/blob/main/docs/research/2026-11-30-droideka-companion-model.md).
