"""Read-only framing audit for a single dark-clad figure on white. Requires Pillow."""
import argparse
import hashlib
import json
from pathlib import Path
from PIL import Image


def measure(path, role):
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    with Image.open(path) as im:
        im.load()
        w, h = im.size
        result = dict(file=path.name, sha256=digest, pixels=[w, h])
        if role == "portrait":
            return result
        if im.mode not in ("RGB", "RGBA") or im.getexif().get(274, 1) != 1:
            raise ValueError(f"{path.name} needs upright RGB pixels for a body audit")
        px = im.load()
        # Require several opaque, non-white samples per row to ignore isolated specks.
        def occupied(y):
            return [x for x in range(w) if min(px[x, y][:3]) < 175 and
                    (im.mode == "RGB" or px[x, y][3] > 192)]

        top, bottom, left, right = h, -1, w, -1
        for y in range(h):
            xs = occupied(y)
            if len(xs) >= max(3, w // 180):
                top, bottom = min(top, y), y
                left, right = min(left, xs[0]), max(right, xs[-1])
        if bottom < 0:
            raise ValueError(f"{path.name} has no usable foreground")
        result["margin_px_ltrb"] = [left, top, w - 1 - right, h - 1 - bottom]
        result["height_px"] = bottom - top + 1
        if role != "profile":
            for tag, frac in (("hand_row", 0.52), ("calf_row", 0.85)):
                y = top + round((bottom - top) * frac)
                row = occupied(y)
                gaps = [b - a - 1 for a, b in zip(row, row[1:]) if b - a > max(3, round(w * 0.03))]
                result[tag] = {"y": y, "interior_gaps_px": gaps}
        return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for role in ("front", "profile", "rear", "portrait"):
        p.add_argument(role, type=Path)
    args = p.parse_args()
    try:
        views = {role: measure(path, role) for role, path in vars(args).items()}
    except (OSError, ValueError) as exc:
        p.error(str(exc))
    flags = []
    if len({v["sha256"] for v in views.values()}) != len(views):
        flags.append("Repeated input bytes")
    bodies = {k: v for k, v in views.items() if k != "portrait"}
    if len({tuple(v["pixels"]) for v in bodies.values()}) != 1:
        flags.append("Body canvas dimensions differ")
    for k, v in bodies.items():
        if min(v["margin_px_ltrb"]) == 0:
            flags.append(f"{k} touches the canvas edge")
        if k != "profile":
            for tag, minimum in (("hand_row", 2), ("calf_row", 1)):
                if len(v[tag]["interior_gaps_px"]) < minimum:
                    flags.append(f"Inspect {k} {tag} for merged silhouettes")
    heights = [v["height_px"] / v["pixels"][1] for v in bodies.values()]
    spread = max(heights) - min(heights)
    if spread > 0.02:
        flags.append("Body height spread above two percent of frame")
    print(json.dumps(dict(views=views, height_spread_pct=round(spread * 100, 3),
                          review_flags=flags,
                          limits="Heuristic rows only. Check pose, landmarks, handedness, "
                                 "background, profile direction and identity visually."), indent=2))
    return int(bool(flags))


if __name__ == "__main__":
    raise SystemExit(main())
