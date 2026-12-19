"""Minimum distance from each enclosure part (tub, lid, light pipes) to each stand-in part.
Run: cad run checks/clearance.py  (from enclosure_v1_devkit/)"""
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))

from cad.build123d import leaves  # noqa: E402
import assembly  # noqa: E402

tree = assembly.assembly().shape
parts = list(leaves(tree, paths=True))
encl = [(p, s) for p, s in parts if p[1] in ("tub", "lid") or p[1].startswith("light_pipe")]
refs = [(p, s) for p, s in parts if p[1] in ("v1_board", "devkit")]
rows = []
for pe, se in encl:
    for pr, sr in refs:
        d = se.distance_to(sr)
        rows.append((round(d, 3), "/".join(pe[1:]), "/".join(pr[1:])))
rows.sort()
for r in rows[:25]:
    print(f"{r[0]:7.3f}  {r[1]:24s} {r[2]}")
out = HERE / "clearance.json"
out.write_text(json.dumps([{"mm": d, "enclosure": a, "part": b} for d, a, b in rows], indent=1))
print("min", rows[0])
