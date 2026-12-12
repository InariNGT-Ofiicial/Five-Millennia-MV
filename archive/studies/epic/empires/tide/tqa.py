from pathlib import Path
import sys,time,os,subprocess,random,hashlib
out=Path(__file__).parent
sys.path.insert(0,str(Path('work/山河长卷')))
from ink import *
import tide as empires
from PIL import Image,ImageDraw
times=[229.45,229.70,230.08,230.51,230.94,231.40,231.93,232.35,232.70,233.23,233.73,234.29,234.69,235.10,235.67,236.08,236.53,236.94,237.38,237.93,238.26,238.59,239.13,239.70,240.15,240.66,241.10,241.61,242.25,242.77,243.36,244.49,244.85,245.34,245.88,246.12,246.78,247.31,247.81,248.06]
def frame(t,w=640,h=360):
 f,c=surface(w,h)
 empires.draw(c,t)
 f.flush()
 return Image.frombuffer('RGB',(w,h),f.get_data(),'raw','BGRX',0,1)
def collect():
 for a in range(0,len(times),20):
  image=Image.new('RGB',(4*385,5*226),'#ced1ca')
  for i,t in enumerate(times[a:a+20]):
   pic=frame(t).resize((384,216));x=(i%4)*385;y=(i//4)*226
   image.paste(pic,(x,y));ImageDraw.Draw(image).text((x+4,y+215),str(t),fill='black',size=11)
  image.save(out/f'qa{a}.jpg',quality=88)
  print('ok',a,flush=True)
def render():
 for n,(lo,hi) in enumerate([(229.40,248.10)]):
  ts=np.arange(lo,hi,.24)
  z=time.perf_counter()
  for t in ts:
   f,c=surface(1920,1080);empires.draw(c,float(t));f.flush()
  print('perf',lo,(time.perf_counter()-z)/len(ts),flush=True)
def movie():
 cmd=[str(FF),'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','640x360','-r','30','-i','pipe:0','-c:v','libx264','-pix_fmt','yuv420p','-preset','ultrafast','-threads','2','-crf','18',str(out/'mini.mp4')]
 p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for k in range(90):p.stdin.write(frame(245.10+k/30).tobytes())
 p.stdin.close();assert p.wait()==0
 print('short',flush=True)
for item in sys.argv[1:]:globals()[item]()
