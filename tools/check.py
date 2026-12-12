"""Check the public source distribution without a GPU, fonts or private audio."""
from pathlib import Path
import ast
import hashlib
import json
import zipfile

root = Path(__file__).resolve().parents[1]
app = root / "work" / "长卷掠城"
def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))

def main():
    py = [p for name in ("archive", "work", "tools") for p in (root/name).rglob("*.py")]
    for path in py+[root/"workflow.py"]:
        compile(path.read_text(encoding="utf-8-sig"), str(path), "exec")
    entries = read(root/"archive/snapshots.json")
    for name, target in entries.items():
        assert (root/name).resolve().is_relative_to(root)
        src = (root/target).resolve()
        assert src.is_relative_to(root) and src.is_file(), target
    graph = ast.parse((app/"score.py").read_text(encoding="utf8"))
    scope = {}
    for item in graph.body:
        if isinstance(item,ast.Assign) and isinstance(item.targets[0],ast.Name):
            key = item.targets[0].id
            if key in ("RATE","COUNT","GROUPS"):
                if key == "GROUPS":
                    expression = ast.unparse(item.value).replace("COUNT / RATE", str(scope["COUNT"]/scope["RATE"]))
                    scope[key] = ast.literal_eval(expression)
                else:
                    scope[key] = ast.literal_eval(item.value)
    rate = scope["RATE"]
    parts = [(group+str(i),round(a*rate),round(b*rate)) for group, times in scope["GROUPS"].items()
             for i,(a,b) in enumerate(zip(times,times[1:]))]
    assert len(parts)==32 and rate==30 and parts[0][1]==0 and parts[-1][2]==scope["COUNT"]==8466
    assert all(v[2]==w[1] and v[2]>v[1] for v,w in zip(parts,parts[1:]))
    times = read(app/"cue-times.json")
    starts = [int(m)*60+float(s) for m,s in (entry.split(":") for entry in times)]
    assert len(starts)==166 and all(a < b for a,b in zip(starts,starts[1:]))
    assert starts[-1]<8466/rate
    refs = read(root/"docs/frame-hashes.json")
    assert set(refs)=={name for name,_,_ in parts}
    for name,a,b in parts:
        assert sorted(map(int,refs[name]))==[a,(a+b)//2,b-1]
    for name,expected in read(root/"docs/data-sha256.json").items():
        assert hashlib.sha256((app/name).read_bytes()).hexdigest()==expected, name
        if name.endswith(".npz"):
            with zipfile.ZipFile(app/name) as z:
                assert z.namelist()==["metres.npy"] and z.testzip() is None
    assert "Dialogue:" not in (app/"canal.ass").read_text(encoding="utf-8-sig")
    print(f"{len(py)+1} Python files, {len(entries)} source paths, {len(parts)} contiguous segments, {len(starts)} cues, 96 frame references. OK")

if __name__ == "__main__":
    main()
