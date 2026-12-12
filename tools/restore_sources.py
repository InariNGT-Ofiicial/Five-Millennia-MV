"""Expand the deduplicated historical source tree into a fresh directory."""
from pathlib import Path
import json
import shutil
import sys

root = Path(__file__).resolve().parents[1]
out = Path(sys.argv[1] if len(sys.argv)>1 else root/"render"/"history-src").resolve()
rows = json.loads((root/"archive"/"snapshots.json").read_text(encoding="utf8"))
out.mkdir(parents=True, exist_ok=False)
for name, target in rows.items():
    here = (out/name).resolve()
    src = (root/target).resolve()
    if not here.is_relative_to(out) or not src.is_relative_to(root):
        raise ValueError(name)
    here.parent.mkdir(exist_ok=True, parents=True)
    shutil.copyfile(src, here)
print(f"{len(rows)} source paths -> {out}")
