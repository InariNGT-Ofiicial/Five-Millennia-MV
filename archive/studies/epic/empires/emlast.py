from pathlib import Path
import sys,time,os,subprocess,random,hashlib
out=Path(__file__).parent
sys.path.insert(0,str(Path('work/山河长卷')))
from ink import *
import empires
from PIL import Image,ImageDraw
times=[53.21,54.05,55.2,56.12,56.82,57.99,58.84,59.34,60.48,61.82,62.59,63.47,64.01,64.85,65.85,66.64,67.58,68.15,68.91,69.65,70.73,71.44,72.01,72.89,73.32,73.77,74.39,74.92,75.64,77.12,78.38,79.18,79.86,80.51,81.33,82.68,83.87,84.65,85.8,86.88,87.19,88.2,89.45,90.31,91.,91.87,92.91,93.61,94.45,95.89,96.84,98.56,99.79,100.96,101.63,102.76,103.53,104.37,105.23,105.88,106.9,107.57,108.52,109.3,109.99,110.39,111.41,112.66,113.84,114.72,115.9,116.64,117.59,118.41,119.62,120.65,121.18,121.71,122.4]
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
 for n,(lo,hi) in enumerate([(52.93,65.29),(65.29,77.77),(77.77,90.06),(90.06,103.85),(103.85,116.38),(116.38,122.48)]):
  ts=np.arange(lo,hi,.24)
  z=time.perf_counter()
  for t in ts:
   f,c=surface(1920,1080);empires.draw(c,float(t));f.flush()
  print('perf',lo,(time.perf_counter()-z)/len(ts),flush=True)
def movie():
 cmd=[str(FF),'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','640x360','-r','30','-i','pipe:0','-c:v','libx264','-pix_fmt','yuv420p','-preset','ultrafast','-threads','2','-crf','18',str(out/'mini.mp4')]
 p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for k in range(90):p.stdin.write(frame(71.59+k/30).tobytes())
 p.stdin.close();assert p.wait()==0
 print('short',flush=True)
collect()
randtimes=[54.18,57.72,61.33,63.17,65.57,68.76,72.43,74.37,76.84,81.79,85.44,88.23,95.63,98.07,103.45,104.57,106.48,108.37,109.71,113.44,117.39,122.46]
digests={t:hashlib.sha256(frame(t).tobytes()).digest() for t in randtimes}
random.Random(526).shuffle(randtimes)
for t in randtimes:assert hashlib.sha256(frame(t).tobytes()).digest()==digests[t]
print('Random-order reproduction matches',len(digests),'samples')
for t in [52.93,56.2,59.12,65.29,66.93,68.52,70.,71.59,74.6,80.52,83.74,86.97,90.06,93.18,96.32,99.31,103.85,105.53,107.1,108.64,110.22,116.38,122.4799]:
 frame(t)
print('Edges OK')
