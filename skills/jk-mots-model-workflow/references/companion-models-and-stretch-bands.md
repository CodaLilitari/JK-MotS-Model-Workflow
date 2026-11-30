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
  placed and turned with the body. Two KEYs started in one COG call run on the same clock.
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

Blender-Sith (proposed on fork branch `red/companion-models-20261130`): `sith.model.stretchBands` has
`stretchFaces`, `bandLimits`, `bandPolygon`, `bandStretch`, `telescopeReach`, `triangleGrid`, `groupCells`,
`fitRigid`, `restFrame`, `pyrFromMatrix`, `halfFrameDrift` and `allocateBands`.

## Companion models

Split the nodes between a body and one or more companions. Each companion carries copies of the shared
ancestors its nodes hang from (meshless rows driven by the same KEY tracks, entry for entry), so every node
poses exactly where the whole model would put it. Keep the shared chain short: the Droideka's companion carries
only the root and the rolling node.

In the level: add the companion's template (`type=cog`, `model3d=`, `puppet=`, `collide=0`, `move=none`),
raise the `World templates` and, if full, `World puppets` counts, list the PUP, and attach the COG to the body
thing. The COG creates and attaches each companion at startup and plays every action on the body and all
companions in one call (`SendMessageEx(cog, user0, action, priority, flags, 0)`). Keep KEY markers in the body's
KEYs only; a companion would raise them again. An AI class that plays KEYs itself needs the same pairing.

Blender-Sith: `sith.model.companionModel` has `splitCompanions`, `companionPup`, `companionTemplate` and
`companionCog`; `sith.audit.hierarchylinks.auditHierarchyLinks` checks the child/sibling links the engine walks.
The fork's [companion-model guide](https://github.com/CodaLilitari/blender-sith/blob/red/companion-models-20261130/docs/companion-models.md)
shows the calls.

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

Software OpenGL and an OpenJKDF2 lineup are evidence of loading and drawing, not retail or gameplay acceptance.
Run the original executable and a gameplay scene before claiming either.

## What the Droideka measured

| | Worst corner, JKU (238 frames) |
| --- | ---: |
| Stretch triangles on single bones (37 nodes) | 0.0357 |
| One model, 41 blend nodes (64 nodes) | 0.0150 |
| Body and companion, 103 blend nodes | 0.0081 (0.0162 at the telescoping reaches) |

Plain triangles stayed exact throughout. In 75 OpenJKDF2 runs in both MAT editions the companion stayed on the
body; thin stripes remained where the source stretches the neck panel 4.3 times. Details and hashes:
[Droideka case](https://github.com/CodaLilitari/JK-MotS-Model-Workflow/blob/main/docs/research/2026-11-30-droideka-companion-model.md).
