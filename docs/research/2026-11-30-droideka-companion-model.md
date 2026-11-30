# A Droideka past 64 nodes: blend nodes and a companion model

**November 30, 2026.** Red ported the Empire at War: Forces of Corruption Droideka to native Jedi Knight 3DO/KEY
for Coda's review. The source is hard-skinned: every vertex follows one bone, and 77 triangles (73 across two
bones, 4 across three) stretch during deploy, undeploy and walk. Rigid JK nodes cannot stretch. Bands on
frame-by-frame *blend nodes* followed most of the stretch inside the 64-node limit of one puppet; a second model
riding on the first carried the rest. No engine change was involved. The candidate files are private review
artifacts; this note records the method, the engine rules and the measurements. [Method
reference](../../skills/jk-mots-model-workflow/references/companion-models-and-stretch-bands.md)

## The engine rules

From the OpenJKDF2 reconstruction of retail JK.EXE 1.01 (Andrei's local checkout):

| Rule | Source |
| --- | --- |
| One puppet track keeps `aCurKfNodeEntryNums[64]` (`RDPUPPET_MAX_NODES`); KEY tracks address nodes 0 to 63 | `engine_config.h`, `types.h` (`rdPuppetTrack`), `rdPuppet_BuildJointMatrices` |
| Retail `rdPuppet_ClearTrackNodes` clears one entry per hierarchy node with no bound; a 67th node reaches the track's KEY pointer | `rdPuppet.c` (bound "added in Grim Fandango") |
| Any thing with `puppet=` in its template gets a puppet; a PUP needs only `joints` | `sithThing.c`, `sithAnimClass_LoadPupEntry` |
| `CreateThing(template, marker)` takes the marker's orientation; `AttachThingToThingEx(..., 0x8)` re-places and turns the attached thing with its parent | `sithThing_CreateThing`, `sithCollision.c`, `sithCogFunctionThing.c` |

## Geometry against the source

Every corner of every face, read back through Coda's native parsers, against the weighted source at all 238
frames of the seven actions:

| Build | Nodes | Worst corner, JKU |
| --- | --- | ---: |
| Stretch triangles on single bones (Coda's selection) | 37 | 0.0357 |
| One model, 41 blend nodes (14 reused slots, 27 added) | 64 | 0.0150 |
| Body and companion, 103 blend nodes (41 + 62) | 64 + 64 | 0.0081 |
| The same with telescoping overlaps | 64 + 64 | 0.0162 at the reaches |

Plain triangles stayed within 0.00000004 JKU. The overlaps were chosen because, without them, the bands follow
their slices but separate into stripes where the source stretches a panel: 5.75 times on the left forearm and main
gun, 4.3 on the spine and neck, 3.4 on the hip and spine. In Red's CPU renders against the source (every third
frame, four sides), source-only pixels fell from 1,584 to 219 and model-only pixels from 5,910 to 2,913. A third
model would not help this method: the hip and front-thigh pair levels off at 0.0060 however many nodes it gets.

Half-frame interpolation error of the blend tracks under JK's linear pitch/yaw/roll interpolation: at most 0.0022
JKU, against 0.0053 for the original bone tracks. The first attempt, with node origins on the rolling node,
reached 0.021; origins at band centres with a mean-inverse rest rotation fixed it.

## In OpenJKDF2

CodaLilitari/OpenJKDF2-MotS-Fixes `main` (2b0a1f4, which includes the Linux agent workspace) was built with
`-DOPENJKDF2_AGENT_HOOKS=ON` on Ubuntu 24.04 and run on Mesa llvmpipe under Xvfb at 1440 x 900. Coda's November 26
lineup scenes (JK1MP `m2.jkl`, flat surfaces, her camera COG) ran for three variants in both MAT editions: her
selection, the two-model candidate, and the candidate's body without its companion. The candidate's COG, attached
to each droid, created the companion and played both models' KEYs in one call.

All 75 runs loaded and played without a failure marker. Every pixel the companion added lay within 12 px of the
body-alone pixels and none was uncovered; held frames one second apart were identical; no live frame of any variant
showed a separate piece. Coverage was identical in both editions. Thin stripes stayed visible in the neck panel
from behind.

The Linux build crashed at level start whenever the game folder held a loose `jkl\` folder: `static.jkl` then failed
to open and `sithCog_ProcessCogs` read the freed static world. Scene files in a GOB avoided it.

Retail JK.EXE, a GPU renderer and gameplay were not tested; acceptance rests with Coda.

## Fingerprints

| Resource | SHA-256 |
| --- | --- |
| Candidate GOB, indexed8 | `d19a73d7719ff52fea859277b427e197719df17d9f99fa07843d43e0661f647b` |
| Candidate GOB, rgb565 | `4e6891e846d81fbb41a988453d702be60e77586d7cb43059d0d16f73263ee255` |
| OpenJKDF2 agent binary, Linux x64, 2b0a1f4 | `993b020232de0bcc3d025d53df8b4f069c3aa05dec6f7d47188e636f1395dc05` |
| OpenJKDF2 source archive with submodules | `03fdc4182ba523151d9d2d5622b442cf340bf6bb61570787698581b2872f6cb2` |
