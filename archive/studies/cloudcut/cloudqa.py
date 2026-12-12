import sys, hashlib, json
from pathlib import Path
sys.path.insert(0,str(Path('work')/'河洛穿云'))
import film
from types import SimpleNamespace
old=json.loads((Path(__file__).parent/'original.json').read_text())
render=film.factory(1920,1080)
keys=[186,187,190,191,193,197,201,205,207,210,213]
new={i:render(i) for i in keys}
film.BASE=Path('work')/'运河风雷'
orig_render=film.factory(1920,1080)
import numpy as np
for i in keys:
 a=new[i]
 b=orig_render(i)
 d=np.abs(np.frombuffer(a,np.uint8).astype('i2')-np.frombuffer(b,np.uint8))
 print(i,hashlib.sha256(b).hexdigest()==old[str(i)],d.max(),int((d>0).sum()),round(float(d.mean()),8))
