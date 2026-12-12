from pathlib import Path
import sys,time
sys.path.insert(0,str(Path.cwd()))
from PIL import Image,ImageDraw
from ink import *
if 'flight' in sys.argv:
 from capital_city import flight as draw
 times=[166.3,167,167.8,168.2,168.8,169.2,169.7,170.4,171,171.9,172.6,173.5,174.4,175,175.5,176,177,177.9]
else:
 from capital import draw
 times=[135.02,135.8,136.8,137.8,138.8,140.3,141.5,142,143.4,144.4,145,146.9,147.6,148.9,149.8,150.8,151.7,152.5,153.7,154.6,155.4,156.4,157.4,158.5,159.7,160.4,161.2,162.4,163,164.2,165.2,166.1,166.2,168.9,170.3,173,175.2,176.4,177.5,178.19,178.4,178.6,179.4,180,180.8,181.6,182.4,183.4,184.2,184.8,185.7,186.9,187.9,188.9,190,191,192.2,193.4,194.4,195,196.3,196.85]
basedir=Path(__file__).parent
for i,t in enumerate(times):
 if i%18==0:sheet=Image.new('RGB',(1152,1296),(16,28,31))
 start=time.perf_counter()
 f,c=surface(960,540);draw(c,t)
 print(t,round(1000*(time.perf_counter()-start),2))
 im=Image.frombuffer('RGB',(960,540),f.get_data(),'raw','BGRX',0,1).resize((384,216))
 ImageDraw.Draw(im).text((5,5),str(t),fill='white',stroke_width=2,stroke_fill='black')
 sheet.paste(im,(i%3*384,(i%18)//3*216))
 if i%18==17 or i+1==len(times):sheet.save(basedir/f'look{i//18}.jpg',quality=91)
