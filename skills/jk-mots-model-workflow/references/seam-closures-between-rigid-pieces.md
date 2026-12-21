# A limb that looks detached in a far bend: open ends at the seams

Use this when a converted character's lower leg, forearm or head seems to come loose when a joint
bends far, although the pieces stay seated on each other. The method and its measurements come from
Coda's and Red's work on 69 Battlefront II and Empire at War players in December 2026. The candidate
files were private review artifacts; this reference shares the method, not the models.

## Tell an open end from a gap

| What you see | Cause | Route |
| --- | --- | --- |
| The pieces drift apart in some KEYs and sit right in others | A KEY moves a node off its seat | Seat offsets and reseating in the [fork guide](blender-sith-fork.md) |
| A piece of the wrong part stays behind when a limb moves | The cut left surface in the wrong piece | Cut lint, in the same guide |
| The joint is seated, and in a far bend you look through the limb's end at the room | The pieces end in open rims, and the engine does not draw the inside of a piece | Close the seams, below |

A rigid piece cut where the source skin crossed a joint ends in a ring of open edges. Its neighbour
begins with the same ring. Standing still the two rings lie on each other. In a far bend they part,
and a look into either open end passes through faces seen from behind, which the engine skips. The
fork's joint-gap audit counts every polygon as cover, whichever way it faces, so it can miss this;
its own limits say so. Find it with a view that culls back faces:

1. Pose the model with the walk, the crouch and a jump, front and rear, every second frame.
2. Draw it with back faces culled against a flat background.
3. Count connected regions. Coda's measure: a body comes apart when a region of 150 pixels or more,
   other than the largest, is on screen at 360 by 450.

Keep the parent's numbers. The same sweep on the candidate is the comparison.

## Close the seams

Coda's way of finding where: weld the open boundary edges of every piece in the rest pose. Edges
that two pieces both have are a seam between them. Three shared edges or more make a seam. This
found the Sullustans' right hip, which matching whole rings between a parent and its child had
missed.

Then each piece gets its own closure on its own side of the seam:

- A run of seam edges that goes all the way round is closed whole. Edges that do not go all the way
  round get the same closure without its last face.
- The closure is a fan from the rim to one new vertex. Its base is the rim's own vertices, so the
  rim shows no crack. It wears the texture of the face on each rim edge, folded back over the edge.
- Start 0.12 rim radii toward the neighbour. If that shows in the rest pose, go flat, then recess
  the closure into its own piece as a socket.
- Pieces that never move against each other in any KEY the model will play are not a joint. Leave
  their seam alone.
- A closure that would take its mesh past 512 vertices, 512 faces or 768 texture vertices goes to a
  piece that rides with the full one and has room, such as the overflow piece of a full torso. That
  piece gets its own copy of the rim. No node is added and no KEY changes. With no such piece the
  closure is left open and named. Close a piece's longest runs first.

**Check the KEYs the character actually plays.** The stock player set in this study used
`ky.pup` and 62 KEYs. For a mod, trace the active puppet and check for scripted stance,
weapon and gesture overrides. A KEY made for another skeleton has tracks at node numbers
that mean something else on your model. Red's first run read every stock KEY, 504 names. The
foreign ones have tracks at node 19 and up, where these players carry the overflow pieces of a full
torso, neck or head, so the tool took the seam between a full piece and its own overflow piece for a
joint. On 16 of 69 bodies it made 177 closures on seams that never open, and they used up room that
real joints then went without. A package that carries converted copies of foreign KEYs has the same
trap in its own folder. Verify the list against the active animation routes.

In Blender-Sith this is `sith.model.seamClosures.closeSeams(model, keys)`, with
`python -m sith.model.seamClosures body.3do out.3do --keys KEY_FOLDER --puppet PUP_FILE` from a
shell; `--puppet` reads only the KEYs the PUP lists. `closeSeamsFiles` does the same from file to
file, and the MCP companion's `close_seams` runs it as a job on copies of the files and writes the
closed model into the job directory. It is on the
branch `red/companion-models-20261221` and in no release yet: check the selected checkout before
relying on it, as for any fork tool. The fork's `docs/seam-closures.md` has the parameters, the
report and the limits.

## Check the exported joint in motion

1. Preserve the source. Write a separate 3DO. For `close_seams` give a `key_dir` and select
   either `pup_path` or a verified list of `keys`. Use the list when the active moves include
   extra scripted tracks. A nonempty `puppet_keys_not_found` means the motion check is
   incomplete. Resolve the missing tracks or document which moves remain untested.
2. Reopen the output. Check `closures_left_open`, the added faces and `read_back` against the
   selected edition. Inspect the per-rim report for skipped edges or empty additions. A
   `closed` status describes generated geometry. It cannot certify that the joint looks right.
3. If a second piece carries a closure, compare the two rims at every authored frame, including
   the last. Inspect intermediate poses during the largest bends. A short sample can miss a
   carrier moving late in a clip. For a wrist, check the solid handle and both hands in profile.
4. Repeat the [same move through the player camera](motion-review.md#verify-the-live-route)
   at normal speed with the exported model. Keep JK and MotS observations separate.

## What the rest pose must still look like

A closure belongs under the skin while the character stands. Compare the rest pose before and after
from at least a dozen sides. The tool lets a closure cover two pixels of body over twelve views at
240 by 300 and records how many each one used. Pixels where the parent showed the room are what a
closure is for and do not count.

Expect a few closures per cohort to settle one step apart when the same model is posed with
different rounding: a closure that covers two or three pixels sits on the threshold.

A closure wears its neighbour face's texture. Where that face is dark, the closed hole reads as a
dark patch. The hole is closed; the patch is a texture decision for whoever owns the surface.

## What this does not fix

- **The notch.** The closures close each piece's end. On the outside of a far bend the two closed
  ends still stand apart, with surface on both sides of the gap instead of the room. Filling it takes
  overlap between the pieces or a joint piece of its own.
- **A robe cut across the legs.** The Jawa still came apart after closing: 404 pixels in four crouch
  frames, down from 9,373 in thirteen.
- **Two shells.** A boot under a trouser leg, a sleeve over a forearm: the two openings share no
  edge, so there is no seam to find. Red's earlier open-end caps help on some of these (one of 21
  Empire at War bodies needed one more cap at a knee after the seams were closed).
- **A full mesh with nothing riding on it.** Split the piece onto an overflow node first; see
  [companion models and stretch bands](companion-models-and-stretch-bands.md). A new node changes
  the joint count every KEY of the package must allow, so it is a package change, not a body edit.
  Blender-Sith's `sith.key.keyWriter.padKeyFilesJoints64` (in `master` since 19 December 2026)
  rewrites a folder of text KEYs with `JOINTS 64` and leaves `NODES` and every track alone, and
  `lintKeyHeader` reports `joints_below_model` for a KEY that was missed. The one body this was
  left open on (six closures on a full torso, 358 KEYs at `JOINTS 20`) has not been rebuilt that way.
- **A mounted rider, a joint inside one mesh.** Different problems.

## Measured

Red, December 14, 2026, fans of one row at 0.12 radii. First run, reading every stock KEY:

| Cohort | Bodies | Came apart before | Whole after | Closures made | Left open | Faces added |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Battlefront II players | 48 | 31 | 29 of the 31 | 1,466 | 219 | 15,572 |
| Empire at War players the earlier ring caps had not made whole | 21 | 21 | 13, and one more with an open-end cap | 650 | 190 | 6,103 |

Left open, Battlefront II: 112 runs under three edges, 52 that would have shown in the rest pose, 55
at a mesh limit. Empire at War: 75, 57 and 58. The largest mesh afterwards had 512 faces. No room
pixel opened on any body. In OpenJKDF2 all 140 runs loaded and drew, both editions of every
candidate beside its parent. Retail was not run.

Of the 113 left at a mesh limit, 77 were on seams that never open and 36 on joints. The 16 bodies
with overflow pieces were then closed again from their parents with the puppet's KEYs and carried
closures: 492 closures (20 carried) where the first run made 652, 5,361 faces where it added 5,788,
and 6 left at a mesh limit, all on one full torso with nothing riding on it. The sweep gave each
the same verdict as before. Room closed in the walk rose by half on two bodies whose neck ring was
now closed and by 11% on one whose waist was. All 32 OpenJKDF2 runs loaded and drew.

One body stayed flagged after its waist and neck were closed, at the same 153 pixels. The picture
showed a sliver of calf at a knee stud, there in the parent too. Look at the frame before you name
a cause.

The fork's joint-gap audit on walk, crouch and jump went from 11,094 daylight findings to 661 on the
first cohort and from 5,390 to 1,526 on the second, with no body worse. Read that as the gap between
the pieces getting cover near the joint; the open ends themselves are what the culled sweep counts.

## Hand it over as a candidate

Change the body 3DO and nothing else. Keep the parent package, name the candidate after it, and put
a receipt beside it: the parent's hash, every seam, every closure with its height and its rest-pose
pixels, every closure left open with the reason. Whoever owns acceptance compares the parent and
the candidate in the game, in each edition.
