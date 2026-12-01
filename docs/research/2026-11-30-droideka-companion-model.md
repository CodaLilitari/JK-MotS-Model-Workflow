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

Retail JK.EXE, a GPU renderer and gameplay were not tested in that lineup; acceptance rests with Coda.

## As an NPC

Later the same day the two models became an enemy: a template, an AI class (LookForTarget, Listen, Follow,
OpenDoors; no fire instinct) and a class COG that rolls the droid after the player, deploys it within 1.7 units,
fires both guns, halves energy damage while deployed, undeploys after 2 s without sight and blows it up when
killed. Every KEY starts on both models in one call and the COG turns both models with the same vector. Two droids
played against Kyle in JK1MP `m2.jkl` with its stock things, in both editions, in the same OpenJKDF2 build. A test
COG sent Kyle out of sight and back, then killed one droid deployed (energy) and one rolling (explosion). Six runs
(two views and a trace per edition), 85 captures each: every droid went through every state in order, both died
where the script killed them, and a trace every half second found the companion at 0.000000 JKU from the body with
identical look vectors in all 268 samples. Kyle's shields fell from 100 to 15 and 30.

| Rule found | Source |
| --- | --- |
| `World cogs` counts placed COGs plus one instance per template that names a COG; JED writes the exact sum (m2: 13 + 28 = 41). Without a free slot the class COG is silently absent | `sithCog_Load`; `GetThingClassCog` returned -1, also for the stock `actor_atst.cog` |
| Actors and players ignore `movesize`; an actor stands at `max(insert offset z, size + 0.005)` above the floor | `sithThing_ParseThingArg` (`THINGPARAM_MOVESIZE`), `sithPhysics_GetThingHeight`; measured 0.085 for size 0.08 |
| The AI turns an actor by writing its orientation; an attached thing does not turn with it | `sithAI_Tick`; only `sithCollision_RotateThing` turns attached things |
| AI mode 0x2000 stops the instincts but not the movement while mode 0x1 is set | `sithAI_EmitEvent`, `sithAI_Tick` |
| A message caused inside a handler runs at once in the same COG instance, on the same symbols | `sithCogExec_ExecuteMessage`; a bolt hitting the other droid froze the firing droid |
| COG arithmetic is floating point and an assignment keeps the value's type | `sithCogExec_FloatOps`, `COG_OPCODE_ASSIGN` |
| A level COG that names a thing without `nolink` receives its pulses and timers | `sithCog_UpdateThingTimer` sends both through `sithCog_ThingSendMessageEx`, which reaches the class COG and linked COGs |
| OpenJKDF2 turns to an idle camera after 30 s without input unless the player has actor flag 0x800000 | `sithControl` |

The models were raised to stand on the floor (insert offset and root at 0.085); every posed vertex moved by
exactly that (worst 3e-9 JKU over 952 posed frames per edition). Retail JK.EXE was not run.

## The Galaxy of Heroes Droideka

### Source

`char_droideka_pre` from SWGOH (Unity 6000.3): Coda's corrected-weight extraction of the mesh (6,386 triangles, 41
bones, 309 soft vertices). The bundle holds eight clips; the extraction skips clips by design, and Red's reader
(`sith.key.unityClip`) decoded them. Its checks pass on all eight:

- curve counts equal the bindings';
- streamed segments meet within 1.3e-7;
- 40 to 42 of 41 to 45 constant positions per clip equal the rest pose;
- the idle and roll cycles close.

Three pistons snap half a turn between two dense rows; JK interpolates that turn over one frame.

### Actions

Roll, hit, idle, fire, deploy and undeploy, plus death. Deploy is cut from `special2_returning` (frames 40-80) and
undeploy from `special2_attacking` (frames 12-31), with their horizontal travel removed.

### Model

0.11197221075913 JKU per metre; about 0.19 JKU tall deployed.

| Version | Worst corner, JKU |
| --- | ---: |
| Stretch triangles banded only (30 blend nodes) | 0.0200 |
| Softly weighted triangles banded too (60 blend nodes, 4 overflow nodes; body 64 + companion 58 nodes) | 0.0105 (idle 0.0031) |

The largest KEY pitch was 53.2 degrees, with rest frames chosen among 24 axis turns.

### NPC and results

`actor_eddka.cog` with the new names and the wrist-tip gun offsets; size 0.07, stand height 0.075. Six runs in
OpenJKDF2 2b0a1f4 (rebuilt from the same source archive; binary SHA-256 `725ac56a...`):

- both editions, cameras A and C, plus a traced run of each;
- the full cycle in both traced runs, both droids killed;
- Kyle's shields went from 100 to 0;
- the companion stayed at 0.000000 JKU with look dot 1.000000 in all 268 traced samples.

Retail JK.EXE was not run.

## Fingerprints

| Resource | SHA-256 |
| --- | --- |
| Candidate GOB, indexed8 | `d19a73d7719ff52fea859277b427e197719df17d9f99fa07843d43e0661f647b` |
| Candidate GOB, rgb565 | `4e6891e846d81fbb41a988453d702be60e77586d7cb43059d0d16f73263ee255` |
| NPC GOB, indexed8 | `3bfccae1a2f406a8193cba734d2ac94c8c92aec7d5abf8c67471a3eb9aff3170` |
| NPC GOB, rgb565 | `c8df761e761c185fb1f86611c9d3c60baf92e492f31423179db137377980081f` |
| OpenJKDF2 agent binary, Linux x64, 2b0a1f4 | `993b020232de0bcc3d025d53df8b4f069c3aa05dec6f7d47188e636f1395dc05` |
| OpenJKDF2 source archive with submodules | `03fdc4182ba523151d9d2d5622b442cf340bf6bb61570787698581b2872f6cb2` |
| SWGOH NPC GOB, indexed8 | `8d59c4b2d5fcdac2b3034c4703d13ad2e0e60bcd5c8d1634cef0c9c34a5aeaa1` |
| SWGOH NPC GOB, rgb565 | `e6a0ce73a9911e70c7def28cbb75915e08f177ee6cec7a7207fb748c22049494` |
