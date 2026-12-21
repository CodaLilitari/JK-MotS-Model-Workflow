---
name: jk-mots-model-workflow
description: Use when inspecting, rendering, building or converting character, creature, vehicle, player-skin, weapon or environment-prop models for Jedi Knight Dark Forces II and Mysteries of the Sith, including Tripo sources, Blender-Sith, native 3DO/MAT export, textures and animation contracts. Sector-based level design belongs to the separate level workflow.
---

# JK / MotS model workflow

Help the user choose a method, then build the model. Offer a few useful alternatives with a recommendation, expected effort, visual tradeoffs, and target compatibility. Do not make them choose among every tool in this package or complete a long questionnaire before work can start.

On first use in a task, run `python scripts/research_updates.py` once to check the portfolio for newer research, unless offline work is requested or network access is unavailable. Continue with the bundled references if the check fails. Offer compatible updates when available; `--apply` preserves local edits and updates research only. See [updates-and-reporting.md](references/updates-and-reporting.md).

For a photoreal character or an optional head donor, use [separate body views and a registered portrait](references/portrait-multiview.md). Check anatomical sides and hand clearance before building the mesh. Keep the headshot out of the body inputs.

For a photoreal face, helmet or costume retexture, use the [Sith Assassin portrait and material bake](references/portrait-and-material-bake.md). Fit the features, mask each visible surface and check how much source detail survives the exported 3DO and MATs. Choose the UV scale and mip layout for the target renderer.

For a targeted gameplay defect, follow the [runtime check](references/motion-review.md#verify-the-live-route). Record the input and visible outcome in the target game. Use the optional OpenJKDF2 tools to identify the active tracks when available.

For character or held-prop animation, start with [one move on one character](references/motion-review.md#start-with-one-playable-case). Follow its input and camera to the selected resources, check the exported motion in Blender-Sith, then trigger that case in the target game before expanding to other characters, moves and editions.

## Reuse supplied source material

Before requesting files, check the current task's attachments, the user's named project inputs and any source records from the approved build. Verify an existing upload by its archive hash and member names when available. Reuse it across the requested variants and games. Keep a short record of the source filename, digest, member-to-resource mapping and build hashes with the project. Distinguish local access, an uploaded source and permission to distribute. Ask once for only the missing inputs when needed.

For an embedded voice, use the selected recordings directly when compatible. Reopen each GOB or GOO and compare the WAV bytes with the supplied members. Verify each skin's sound class, taunt table and static sound slots. Test playback with loose overrides absent. Keep reference-only and linked builds opt-in when the user requests embedding.

## Pick the route

Infer the character, available source assets, desired appearance, and target game from the request and project. If a consequential choice is missing, ask briefly while preparing independent work. Keep an existing successful model and improve its weakest part instead of automatically regenerating it.

| User's priority | Recommend | Useful alternative |
| --- | --- | --- |
| Fast playable result, familiar humanoid proportions | Reskin or reshape a working stock-rig model | Licensed donor split into the same rigid body parts |
| A generated armored humanoid or supplied Tripo GLB | Preserve the generated source, slice rigid parts with UV continuity, fit a known stock hierarchy, and bake separate game atlases | Remodel the critical helmet/hand/joint regions manually |
| A statue, brazier or other environment prop | Measure the actual generated polygons and exported records, preserve the silhouette, and deliver a native prop with placement dimensions | Model a simple prop directly; hand sector, collision and moving-object work to the level workflow |
| Distinct creature with familiar movement | Stock skeleton plus authored silhouette, rigid attachments and deliberate texture space | Partial generated skull/torso plus manual limbs and cleanup |
| Unusual proportions or new movement | Custom hierarchy and a matched KEY/PUP set, following the *method* demonstrated by TDIR | Approximate the silhouette on stock animation for a smaller first release |
| Detailed mechanical/organic model | Keep a detailed source; retopologize or reduce a separate game mesh, then bake color and selected relief cues | Direct low-poly modeling with painted or procedural textures |
| Highest fidelity on a modern engine | Separate enhanced-engine asset profile | Maintain a conservative retail edition alongside it |
| New first-person hands or weapon | Author and test the actual view-model path as a separate asset | Third-person-only skin with its scope made clear |

Explain the recommendation in ordinary terms: for example, “For this character I would keep the stock movement and build a new head and torso. It gets you a playable version sooner; a custom rig would give better limb proportions but requires a new animation set.”

Read [methods-and-options.md](references/methods-and-options.md) for the fuller decision guide and example requests.

For hosted Tripo models, read [the conversion method and count ledger](references/tripo-to-jk.md); requested quads, downloaded polygon records, GLB triangles and emitted native counts are different quantities. Hosted Tripo and local TripoSG are distinct routes. For statues and other environment models, use [the prop guide and level handoff](references/environment-props-to-jk.md). For a custom voice, read [Suno takes to a game sound class](references/generated-character-voice.md). Existing supplied outputs can be reviewed without starting another generation.

For a character that separates during an idle or fidget, follow [the player-slot diagnosis](references/player-idle-slot-collisions.md). Check the numbered track against the selected picker, world or cosmetic body. For an extra face or limb mesh, follow its name across roles and verify its contact through the failing frames.

For a small playable character that needs stock animations and Kyle's hitbox, follow [SMLiberator's ghost-node case study](references/ghost-node-player-skins.md). Map numbered tracks and meshless parents, check the entire puppet for slot conflicts, and compare foot contact and player collision separately.

## Inspect or render existing native models

For an existing JK/MotS 3DO or a model package, use our **Blender-Sith Agentic fork directly** for the Blender import. Read [the direct import recipe](references/blender-sith-fork.md#direct-native-import-for-inspection-and-screenshots). The [release/install guide](references/blender-sith-fork.md) distinguishes release evidence from the selected local installation. Load its verified source, register it in a disposable background process, and call `sith.model.model3doImporter.import3do(...)` with the actual MAT directory and CMP. A separately reconstructed mesh or independent parser can supplement diagnostics; it does not satisfy a requested fork import. Record the loaded module paths and source hashes, the Blender runtime, source assets, import parameters and any adaptations in the job receipt. If the direct import fails, preserve the failure and repair the task adapter or report the blocker before switching routes. Malformed-file recovery is a separate, explicit choice with retained diagnostics; it does not reconstruct missing source data.

For default Blender-Sith inspection, conversion, export or regression jobs, first run `python scripts/resolve_install.py` from this skill with Python 3.11 or newer. It verifies the shared private current-install manifest and returns the exact add-on, source root and runtime; use those paths in the job. It does not launch Blender, select a newer release or enable desktop preferences. A missing or invalid manifest is an installation blocker, not permission to use an old checkout, ambient `sith` or a runtime found on PATH. Explicitly requested historical/upstream comparisons may instead use a deliberately selected, separately verified source and runtime without changing the current install. See [shared installation resolution](references/blender-sith-fork.md#resolve-the-shared-current-installation).

Recover the exact requested package/version first and inspect its native records before rendering. The current fork imports **geoset 0 only**; examine other geosets separately and do not describe one Blender view as an all-LOD or runtime check. Preserve the native geometry and textures in the inspection scene. Put deliberate presentation changes in a separate scene or material copy and record them. Deliver inspected HD views with useful front/side/rear or detail coverage, an editable Blender scene when appropriate, and a concise account of verified issues and untested runtime behavior. See [Blender control and rendering methods](references/blender-export-and-baking.md).

For **Blender-Sith 1.4.0**, use the [model and animation audits](references/blender-sith-fork.md#140-model-and-animation-audits) to check a native mesh budget, a rigid cut, a moving joint or a suspect KEY. The guide covers pivot helpers and the equivalent Python and MCP routes. For older scenes, retain the [native pivot and binding rules](references/blender-sith-fork.md#120-native-pivots-and-binding-audit) and [API migration notes](references/blender-sith-fork.md#110-integration). Export through the explicit exporter modules; choose the [JKDF2 or MOTS KEY target](references/compatibility.md#select-the-key-export-target), and use the [baked-image MAT route](references/blender-export-and-baking.md#native-mat-export-from-baked-images) with an explicit encoding and real CMP for indexed output. Successful source/package validation does not change a local installation: resolve and verify its selected add-on/runtime before using these APIs.

## Work from source to game

1. **Reference and plan.** Identify the exact design/variant, lawful starting assets, and features that must survive at game size. Save editable source and a small set of matched reference views. For animated models, choose stock or custom animation; for a prop, establish units, footprint, height, facing, origin and intended placement before fine geometry.
2. **Build the parts.** Use Blender modeling, licensed donor geometry, or local image-to-3D for the parts each handles well. For characters, keep both complete source hands at their authored size on their wrist joints. Never cut off or shrink a body hand for a stock weapon attachment. Recover missing geometry from the original mesh and compare both hands on the bare export. AI can supply coarse form; inspect and repair joints, fingers, teeth, sockets, thin sheets and hidden backs. Use [the Tripo conversion recipe](references/tripo-to-jk.md) for a supplied generated humanoid, or [partial-generation.md](references/partial-generation.md) for selective local parts.
3. **Make surfaces readable.** Choose hand painting, procedural color, generated source textures, projection, or a high-to-low bake. Use a neutral color pass as the main reusable texture; test any painted light or AO as a deliberate style choice. See [textures-and-imagegen.md](references/textures-and-imagegen.md).
4. **Prepare the game mesh.** Preserve useful silhouette and joints, reduce invisible/interior detail, allocate UV space intentionally, and bake onto a separate export candidate. See [blender-export-and-baking.md](references/blender-export-and-baking.md) for CLI/UI choices and export recipes.
5. **Bind the animation contract where needed.** Use the native binding audit to establish which joint each KEY track drives. For a visible seam, examine contrasting rigid-part colors in the failing pose. Run cut lint for wrong-piece faces and the joint-gap and seat checks for pose-dependent separation. Record the reference used when the body was cut and keep the same KEY, frames and view for the comparison. JK/MotS rigid mesh hierarchy and indexed KEY tracks need agreement on indices, parents, pivots and PUP references. Extra geometry nodes may also require larger KEY `JOINTS` allocations. Past 64 animated nodes, or where the source stretches triangles between bones, use [companion models and stretch bands](references/companion-models-and-stretch-bands.md). A changed filename or player profile does not retarget animation. A static prop needs a deliberate native hierarchy and bounds, without an unrelated humanoid rig. See [compatibility.md](references/compatibility.md).
6. **Integrate the intended role.** Distinguish SP actor, SP player replacement, MP selectable skin, first-person view model, and third-person weapon. If a custom voice is requested, select clean performances, preserve float masters, bind the actual SND triggers and exercise interruptions/repetition using [the voice workflow](references/generated-character-voice.md). Package the resources each actually uses; derive needed stock resources locally from the user's installation. See [runtime-and-packaging.md](references/runtime-and-packaging.md).
7. **Review the result in its target.** Inspect the source, exported model, texture mapping, and relevant movement/weapon cases. Choose native Windows, WSL/Wine virtual-display retail, or OpenJKDF2/OpenMotS harness checks from [testing-methods.md](references/testing-methods.md). For connected multiplayer claims use actual separate clients. Record the exact version tested and the remaining limitations; offer a useful partial result when the requested runtime is unavailable.

The sequence is adaptable: an existing skin with a texture change does not need a new generation pipeline. A source-only modeling request does not require game deployment. Retain the user's requested scope and existing authorization.

## SBX SE build storage

For each target and required edition, keep one current full build and one verified rollback. Keep intermediate character revisions as editable sources, changed resources and a manifest with the base archive hash and rebuild instructions. Use the verified delivery as the full copy when possible. Record the keeper path, ZIP member if applicable and SHA-256 before retiring a duplicate. Check live consumers and leave a tested recovery path for any archived rebuilds.

Reuse a clean test runtime with separate writable state per run. Keep shared files immutable and split hard links before edits. Retain final footage, settings and useful evidence. Release scratch frames only after verifying the retained render decodes and covers the needed take. Keep unique captures and failed cases that still matter for diagnosis. For existing files, stay within the user's cleanup authorization.

## Use help where it changes the result

ChatGPT Pro is useful for reference comparison, difficult anatomy, alternative construction plans, source analysis and reviewing actual views. Local Codex workers are useful for independent parsing, focused Blender scripts and export checks. Give each a bounded question or owned component and verify consequential findings yourself. See [advisory-and-delegation.md](references/advisory-and-delegation.md) and the packet template in [assets/review-packet.md](assets/review-packet.md). This skill works without any paid service or particular collaborator identity.

For local 3D generation, choose the direct model runner or a verified ComfyUI API workflow using [local-generation-automation.md](references/local-generation-automation.md). Check the installed node/model inventory, prepare the input actually reaching the encoder, preserve the workflow and intermediate outputs, and generate only the useful missing part.

Keep dependency environments, generated models, capture trees and builds physically outside Git checkouts without links back into them. Serialize Git work per checkout and give broad read-only queries actual process deadlines. Preserve exact source/output hashes so an older receipt is not mistaken for validation of a later model.

## Small tools

- `python scripts/inspect_contract.py --model candidate.3do --keys idle.key walk.key` reports hierarchy and KEY allocation consistency. Add `--reference-keys` and `--detail-start` when appending detail to a preserved rig. It reads files and does not fix them or certify playability.
- `scripts/probe_blender_sith.py` reports selected exporter behaviors using synthetic geometry, including deliberate modifier rejection versus silent base-mesh export. Read its help/reference before using it with the installed Blender and add-on; it is not the complete upstream core/application suite.
- `scripts/resolve_install.py --regression-output <absolute-new-external-directory>` verifies the current install and emits an exact `regression_argv` list without running it. Execute that list only for an authorized check; preserve its launcher receipt and measured runtime identity. The older probe above is a focused diagnostic, not the current release's full regression gate.
- [assets/model-plan.json](assets/model-plan.json) is a compact planning/evidence template; adapt it to the task rather than requiring every field for simple edits.
- [assets/runtime-test-plan.json](assets/runtime-test-plan.json) records exact engines, wrappers, graphics/material settings, camera cases and results. It starts with every case marked `not_run`.
- `scripts/prepare_finding.py` creates an optional local findings email draft. Reporting to `lilitarikiralv@gmail.com` requires explicit user permission for the displayed recipient, subject, body and each attachment before sending through an available email route. Never report automatically; follow [updates-and-reporting.md](references/updates-and-reporting.md).

## Research to consult when needed

- [Downloaded corpus](references/downloaded-corpus.md): actual mod/skin/weapon packages, tool archives and native file evidence; includes a portable inventory with package hashes and explicit exclusions.
- [MotS native examples](references/downloaded-model-integration.md): cosmetic skins versus personality/weapon/body-state changes, registry checks, carried geometry and custom creature rigs.
- [Native tools and templates](references/downloaded-tools-geometry.md) and [material converters](references/downloaded-material-tools.md): exact template contracts, versioned authoring tools, indexed/16-bit choices and cells/mip preservation.
- [Additional animation](references/additional-geometry-animation.md), [surface methods](references/additional-surface-methods.md) and [model diagnostics](references/additional-discord-model-methods.md): attributed methods, controlled comparisons and unresolved hypotheses.

- [jke-tdir-shred-research.md](references/jke-tdir-shred-research.md): historical alternatives, measurements, sources and credit.
- [community-modeling-research.md](references/community-modeling-research.md): attributed character hierarchy, pivot, animation-event, skin and POV methods.
- [community-surface-research.md](references/community-surface-research.md): community MAT, palette, UV, shading and exporter choices.
- [blender-sith-audit.md](references/blender-sith-audit.md): the dated upstream/project-wrapper baseline; consult the fork guide for later changes.
- [blender-sith-fork.md](references/blender-sith-fork.md): version-specific evidence, shared installation, MAT/KEY APIs, strict/recovery import, precision, background jobs, optional MCP and tested limits.
- [tripo-to-jk.md](references/tripo-to-jk.md): Red’s separate Mando OC and Mandalorian Red examples, rigid slicing/fitting, baking, palette and weapon-hand lessons.
- [companion-models-and-stretch-bands.md](references/companion-models-and-stretch-bands.md): Red's FoC Droideka methods for more than 64 animated nodes (a companion model on its own puppet) and for triangles a skinned source stretches between bones (banded blend nodes), with checks and an OpenJKDF2 agent-workspace test.
- [seam-closures-between-rigid-pieces.md](references/seam-closures-between-rigid-pieces.md): Coda's shared-edge seams and Red's closures for a limb that looks detached in a far bend because its pieces end in open rims, with the rest-pose rule, what the method leaves open and measurements on 69 players.
- [rigid-joint-and-face-diagnostics.md](references/rigid-joint-and-face-diagnostics.md): Red's later exact-pose ownership checks, centred caps, proportion adapters, measured native-face counts and matched clay/albedo face registration.
- [environment-props-to-jk.md](references/environment-props-to-jk.md): Wren/Lily prop practice, source versus native counts, silhouette and fit repairs, shared-atlas repaint checks, and Dot Lilitari's separate Kestrel level/resource handoff.
- [generated-character-voice.md](references/generated-character-voice.md): Lily/Red/Andrei’s Suno-to-SND method, whole-phrase editing, loudness, runtime corrections and incomplete water coverage.
- [research-index.md](references/research-index.md): reusable findings and their strength of evidence.
- [source-archive.md](references/source-archive.md): original links, verified archive alternatives and local licensed source snapshots for offline evidence.

Do not turn a measured successful example into a universal engine limit. OpenJKDF2, patched JKE, original JK, and original MotS are separate targets. An attractive Blender view, parseable 3DO, successful hosted start, and connected multiplayer session establish different things. Keep those distinctions concise and relevant to the user's choice.
