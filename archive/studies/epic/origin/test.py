import os,sys,math,time
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'work/山河长卷'))
from ink import *
from PIL import Image, ImageDraw
if len(sys.argv)<2:
 from draft import *
 frames=[('title',[.63,1.52,2.92]),('split',[3.35,3.91,4.58]),('sculpt',[5.02,5.82,6.33]),('sands',[6.58,7.4,8.73]),('record',[9.77,10.29]),('shooting',[10.81,11.33,11.95]),('crossing',[12.87,13.25,13.84,14.53,15.41]),('flood',[15.81,16.45,17.41,18.2])]
 frames=[(globals()[f],t) for f,seq in frames for t in seq]
 title='draft'
else:
 import origin
 frames=[(origin.draw,float(t))for t in sys.argv[2:]]
 title=sys.argv[1]
W=400;H=225;cols=4
out=Image.new('RGB',(cols*W,math.ceil(len(frames)/cols)*(H+19)))
d=ImageDraw.Draw(out)
for i,(func,t) in enumerate(frames):
 x=i%cols*W;y=i//cols*(H+19)
 a=time.perf_counter()
 f,c=surface(960,540);func(c,t);f.flush()
 ms=(time.perf_counter()-a)*1000
 out.paste(Image.frombuffer('RGB',(960,540),f.get_data(),'raw','BGRX',0,1).resize((W,H),Image.Resampling.LANCZOS),(x,y))
 d.text((x+6,y+H+2),str(t)+'    '+str(round(ms,1))+' ms')
out.save(Path(__file__).with_name(title+'.jpg'),quality=92)
