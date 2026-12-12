import sys,time,math,statistics
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'work/山河长卷'))
import origin
from ink import *
marks=[0,.03,3.1,3.37,4.91,6.46,9.37,10.74,12.37,15.71,18.52,20.36,23.51,24.85,28.11,29.46,31.35,34.41,36.47,38.92,40.55,43.59,46.66,48.25,51.37,52.54,52.93]
points={max(0,min(i+math.floor(m*30),1587)) for m in marks for i in [-1,0,1,2]}
prev=[]
for n in sorted(points):
 t=n/30
 f,c=surface(640,360);orig=tuple(c.get_matrix())
 start=time.perf_counter();origin.draw(c,t);f.flush();prev.append((time.perf_counter()-start)*1e3)
 assert tuple(c.get_matrix())==orig
 assert np.frombuffer(f.get_data(),np.uint8)[3::4].min()==255,(n, np.frombuffer(f.get_data(),np.uint8)[3::4].min())
print('passed',len(points),round(statistics.median(prev),2))
