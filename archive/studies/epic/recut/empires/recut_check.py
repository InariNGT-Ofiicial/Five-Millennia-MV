from pathlib import Path
import sys
sys.path.insert(0,'work/长卷重剪')
from epic import engine,PARTS
from hashlib import sha256
from random import Random
fn=engine("empires",320,180)
edges=[52.93,55.66,56.2,59.12,65.29,66.93,68.52,70,71.59,74.6,76.16,77.77,80.52,83.74,86.97,88.1,88.58,90.06,90.83,91.61,92.47,93.18,96.32,99.31,103.85,105.53,107.1,108.64,110.22,116.38,118.61,121.46,122.48]
start=min(x for _,name,x,y in PARTS if name=='empires')
end=max(y for _,name,x,y in PARTS if name=='empires')
ids=sorted({round(e*30)+i for i in range(-2,3) for e in edges if start<=round(e*30)+i<end})
hashes={j:sha256(fn(j)).digest() for j in ids}
print(len(hashes),len(set(hashes.values())))
for j in Random(415).sample(ids,19):assert sha256(fn(j)).digest()==hashes[j]
print('19 repeat ok')
