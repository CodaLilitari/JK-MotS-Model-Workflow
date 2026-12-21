# Photoreal characters from multiple views

## Prepare a body set and a separate portrait

- Recover the approved likeness and the costume artwork. Review the previous model's own notes for concessions made to its rig, budget or camera. Record which source controls the face, proportions, wardrobe and hidden surfaces. An earlier stylized study can guide construction without transferring its facets to the new likeness.
- Make the front view first. Use that image to condition the back, then both views to guide the profile. Keep a single full-length figure per file, a neutral A pose, even light, white background, level long-lens framing and a shared crown-to-sole scale. Leave white space around the head, soles and each hand. Keep elbows, wrists and knees readable. Separate loose cloth that would bridge limbs or hide the shoulder cuts when the design allows it.
- Name the profile by the anatomical side visible and record which way the nose points. Track one asymmetric landmark per side. A right shoulder plate appears on the viewer's left from the front and right from the rear. Match the upload interface's actual orientation diagram. Mirroring an image swaps the costume and face.
- Compare the silhouette and the heights of the eyes, shoulders, belt, fingertips, knees and heels. Review both hand shapes and the side-to-back continuity of cloth, straps and boots. Record discrepancies and the authoritative angle. Generated views are estimates of a volume. A side view naturally overlaps the limbs.
- Keep the portrait outside the body folder. For an optional donor, use a level frontal view with relaxed closed lips, visible pupils, jaw, crown, neck and matching hairline. Check the actual body head first. Use a donor if the small head cannot preserve the likeness. A headshot in a body view slot can change scale or proportions.

For a dark figure on white, run this optional read-only check with Python and Pillow from the skill folder.

```sh
python scripts/check_multiview.py front.png profile.png rear.png portrait.png
```

It records SHA-256 hashes, dimensions, silhouette margins and gaps near hand and calf height. An exit code of 1 means inspect the flagged inputs. The two percentage point height threshold and the two sample rows are screening heuristics. They cannot prove identity, pose, hand anatomy or 3D agreement. Light clothing, reflections and shadows can fool the mask. Check the design by eye before repeating any generation.

## Spend the next pass on the demonstrated problem

Once the shape is approved, follow the [Sith Assassin bake](portrait-and-material-bake.md) to carry the registered detail into the exported 3DO and MATs.

1. Preserve input roles, original files and task settings. Follow the [topology ledger](tripo-to-jk.md) for each download. Red's R8 portrait donor B recorded 4,397 faces at 4K. The separate R9 body used front and back references and recorded 11,952 faces at 4K. These are historical Smart Mesh results with quads selected. Measure the downloaded polygons, triangle equivalents and per-part export costs separately. These figures do not prescribe future settings.
2. Compare the face to the likeness with the same camera, level the pupils and normalize distances by pupil separation. Check canthal tilt, eye widths, iris placement, nose base and mouth. Compare clay, unlit texture and shaded views before choosing to resculpt, reproject the paint or try a donor. Carry any geometric correction across coincident UV splits. See [face registration and rigid joints](rigid-joint-and-face-diagnostics.md).
3. Preserve original limb lengths when fitting a stock rig. Compare shoulder-to-elbow, forearm, thigh and shin lengths before and after. An earlier fit lengthened the arms by 34-38 percent. Test rigid cuts and character-specific rest offsets while keeping the animation node mapping, then exercise a demanding pose. Check both sides of the joint for a hole, overlap, a flat exposed cap or paint discontinuity. Distinguish a waist track shift from a torso cut error.
4. For hair, check the root color and the actual underlayer coverage separately. Inspect neutral and both head turns, including behind the ears. At a suspect seam reproduce the exact angle, try one reversible change and compare at fixed scale. Count visible background within the same region only. A closed mesh can still show a bad cap, and tiny silhouette steps may already occur on the stock control.
5. Prove one exported case with [Blender-Sith](blender-sith-fork.md) and the [player camera](motion-review.md#start-with-one-playable-case) before scaling up. Retain the file hashes, failing angle or frame and limits of each test. A reference packet alone establishes no game result.

These examples come from Red's R8 and R9 character notes and joint investigations, Coda's R9.4 and R9.9 checks and the earlier Light Sith shoulder review. Keep private source art and review conversations out of shared workflow distributions.
