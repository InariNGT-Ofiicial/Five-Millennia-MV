from pathlib import Path
import sys,time,subprocess
sys.path.insert(0,str(Path.cwd()))
from PIL import Image,ImageDraw
from capital import *
basedir=Path(__file__).parent
times=[135.1,138.8,140,141.6,142.6,143.7,148.7,150.8,152.24,153.19,155.4,160.66,163.2,166.33,167.66,168.38,169.27,169.9,170.54,171.15,172.5,173.5,174.74,175.68,176.7,177.53,178.6,179.73,181.75,182.77,184.3,187.43,188.8,190.4,192.6,196.79]
for i,t in enumerate(times):
 if i%18==0:sheet=Image.new('RGB',(1152,1296),(16,28,31))
 start=time.perf_counter()
 f,c=surface(736,414);draw(c,t)
 print(t,round(1000*(time.perf_counter()-start),2),flush=True)
 im=Image.frombuffer('RGB',(736,414),f.get_data(),'raw','BGRX',0,1).resize((384,216))
 ImageDraw.Draw(im).text((5,5),str(t),fill='white',stroke_width=2,stroke_fill='black')
 sheet.paste(im,(i%3*384,(i%18)//3*216))
 if i%18==17 or i+1==len(times):sheet.save(basedir/f'look{4+i//18}.jpg',quality=91)
out=basedir/'flight.mp4'
cmd=[str(FF),'-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s','640x360','-r','30','-i','pipe:0','-c:v','libx264','-pix_fmt','yuv420p','-threads','2','-preset','veryfast','-crf','18',str(out)]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
try:
 for j in range(75):
  f,c=surface(640,360);draw(c,169.94+j/30);p.stdin.write(f.get_data())
finally:p.stdin.close()
print('anim',p.wait(),out.stat().st_size)
