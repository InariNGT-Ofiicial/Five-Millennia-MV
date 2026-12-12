from pathlib import Path
import sys,time,subprocess,hashlib
sys.path.insert(0,str(Path.cwd()))
from capital import *
basedir=Path(__file__).parent
out=basedir/'scene-joins.mp4'
cmd=[str(FF),'-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s','640x360','-r','30','-i','pipe:0','-c:v','libx264','-pix_fmt','yuv420p','-threads','2','-preset','veryfast','-crf','18',str(out)]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
ix=[134.96,141.17,144.2,147.42,155.25,166.14,178.49,184.5,187.54,193.6,196.88]
checked={}
try:
 for t in ix:
  n=round(30*t)
  for j in range(-4,6):
   f,c=surface(640,360);draw(c,(n+j)/30);p.stdin.write(f.get_data())
   if j==0:checked[n]=hashlib.md5(f.get_data()).hexdigest()
finally:p.stdin.close()
assert p.wait()==0
for n in reversed(checked):
 f,c=surface(640,360);draw(c,n/30);assert hashlib.md5(f.get_data()).hexdigest()==checked[n]
print('Ok', len(checked), out.stat().st_size)
