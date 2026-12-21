# Registered portraits and material detail for JK and MotS

Use this when a likeness softens in game, paint crosses onto adjacent surfaces, or armor and cloth look alike. Start with one face or plate on the approved rig. Save the original 3DO, MATs and a matching camera view for comparison.

## Fit the surface first

1. Keep the [full-body views and portrait](portrait-multiview.md) separate. Use the body views to judge proportions and the close-up to judge features. For existing armor, use the fitted plates and the original art for each side.
2. Compare the clay silhouette in front, profile and three-quarter views. Fix an inaccurate shape before projecting. Sith Assassin used the existing head with small edits to the jaw, cheeks, eye sockets and lips. A donor makes sense only if the likeness still needs different geometry.
3. In the rest pose, mark the same points on the model and the image. Fit the horizontal center and scale from paired landmarks. Match vertical positions at the chin, lips, nose, eyes, brows and hairline with piecewise linear interpolation. Inspect an overlay between the anchors. For a helmet, fit each plate from visor corners, seams and emblem edges. Check asymmetry before mirroring.
4. Save the fitted mapping and use it for both preview and export. For a top-left source point `(x,y)` on an image of size `W x H`, Blender corner UVs are `(x/W, 1-y/H)`. Give the face or plate its own material where it needs more pixels. Split UV corners at seams without splitting the rig.

## Bake visible detail into color

- Rasterize each source view with a depth buffer. For each destination texel, reconstruct its surface position from the triangle, then project into the fitted view. Reject hidden, back-facing and background samples. Use a material or feature mask as well. A foreground hair strand can pass a depth test and still pick up a second eye. A strap can pick up a chest emblem the same way.
- Blend the best supported views at the edges. Preserve the approved base in unseen areas. Check the hairline, hood, ears and neck in profile, including the transition out of the portrait material. Match exposed skin across the body under neutral lighting.
- Separate fabric folds and weave, leather grain and worn metal edges. Keep fine marks at a scale visible after export. Inspect the color alone for baked glare, dark seams and erased details. Keep moving highlights out of the base color.

## Choose a texture layout

**Sith Assassin used local RGB565 tiles.** The portrait was aligned with nine height anchors. Six overlapping 256 x 256 crops in two columns and three rows kept one painted source pixel per output texel before quantization. The crop stride was 192 across and 180 down. Refit these values to each subject. The later texture pass retained these tiles and extended the portrait blend around them.

- Reconstruct each polygon's source coordinates. Fit the whole polygon within a padded crop. If it crosses a boundary, recenter a crop or assign another page. Avoid shrinking an entire atlas onto one catch-all tile. Assassin reassigned 142 overflow polygons across local crops, including one in the repurposed `hdatlas` slot.
- For crop bounds `(l,t,r,b)` and output size `w x h`, use `U=w*(x-l)/(r-l)` and `V=h*(y-t)/(b-t)-h`. Keep corners within `[0,w] x [-h,0]` for this layout. Assassin padded body bounds by six source pixels and averaged four samples per body texel. The 94 single-level MATs included 81 body pages, the extra crop, six portrait pages and six small swatches. Check each target's budgets before adopting these counts.
- Export the remapped 3DO together with its MATs. Use consistent dither at shared source coordinates and check reserved colors on opaque surfaces.

**Rahn R11C used larger pages with a logical 256 UV span.** Verify this convention in the intended renderer before using it. For a square page of side `s`, map top-left page coordinates to `(256*x/s, 256*y/s-256)`. On the 2048 linen page, the center is `(128,-128)`. Inspect overlapping coverage and triangles that hit no texels. Extend the nearest valid colors into empty gutters before filtering. Generate each smaller level from unquantized color, then lightly dither and pack each level independently into RGB565. The linen page stored four levels including the base.

## Use the Blender-Sith texture tools

Check the live tool catalog. The [portrait preview with examples](https://github.com/CodaLilitari/blender-sith/blob/024a35a1f1b8cdf74eebc846f0b93ca5e1c3ce86/docs/texture-jobs.md) adds three jobs. Earlier releases may lack them. Work on exported copies with an explicit MAT folder, one model at a time.

1. Call `audit_uv_coverage` with `model_path`, `mat_dir` and `mip_levels` set to `[0, 2]` when both levels exist. Use `logical_size=256` only for 2.1 files targeting the capped grid. Use the same setting for preview and projection. Inspect `audit.uv_coverage.per_level` and the full report by material. Separate nonzero-area misses from lines and intentional point swatches. A successful job can still flag faces for review.
2. Run `render_material_preview` to compare unlit MAT color with rigid joint IDs. For indexed pages include `cmp_path`. Use the same `center`, `span`, `size` and `yaw` on both exports. Use `key_path` and `frame` for a single pose. Keep camera and game validation separate.
3. Use `bake_rgb565` for an opaque PNG or a masked rest-pose projection onto one opaque, single-cel RGB565 material. For a projection, give the reference PNG a tightly fitted alpha mask. Copy the mip-zero camera, identify the MAT and supply anchors as `[preview_x, preview_y, png_x, png_y]` in top-left pixels. Span the whole feature vertically. Record `dither_seed` and `max_mips`. Review the painted texel count, shared samples, decoded MAT and matched before/after views. Unpainted words are preserved on matching existing levels. Keep source assets and validate the new output separately.

## Prove the result

1. Compare the original and exported geometry, hierarchy, pivots, face order, normals and flags for a texture-only change. Check material references, valid UV indices, finite bounds, page dimensions, mip payload sizes and target limits.
2. Reopen the exported pair. Compare front, profile and three-quarter views at the same framing, then inspect gameplay distance for seams, shimmer or lost markings. Record hashes and the specific angle that exposed the defect.
3. Check [one playable case](motion-review.md#start-with-one-playable-case) in each requested game before expanding the pass. Record JK and MotS evidence separately. Distinguish a decoded texture, an exported-model preview and a live player-camera result.

## Local examples

- `Hooded-Duelist-01/Rig-01/sculpt.py` contains `reg` and the per-corner portrait mapping.
- `Voices-02/Texture/Source/` contains `Retile.py`, `tiles.tsv`, `Bake.cpp` and `check.py`. Follow the coordinate conversion through to the exported files. `Voices-02/Texture/Compare.html` shows the comparison.
- `Rahn-Face-11C/alignment.py` and `Rahn-Face-11C/loom.cpp` cover fitted projections and the larger-page bake.

These are project-relative examples. Keep private artwork, generated outputs and account details outside the skill.
