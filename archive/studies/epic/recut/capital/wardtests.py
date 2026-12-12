import time,sys
from pathlib import Path
sys.path.insert(0,str(Path.cwd()))
from capital import *
from PIL import Image,ImageDraw
for name,a,b,step,cols in [('rush',5070,5117,2,4),('turn',4989,5070,3,4),('climb',5220,5311,3,4),('pass',5117,5220,3,5)]:
 frames=list(range(a,b,step))
 w=416 if cols==4 else 336;h=round(w*9/16)
 sheet=Image.new('RGB',(cols*w,((len(frames)+cols-1)//cols)*h))
 dt=[]
 for j,n in enumerate(frames):
  f,c=surface(2*w,2*h);now=time.perf_counter();draw(c,n/30)
  f.flush();dt.append(time.perf_counter()-now)
  tile=Image.frombuffer('RGB',(w*2,h*2),f.get_data(),'raw','BGRX',0,1).resize((w,h))
  ImageDraw.Draw(tile).text((4,4),str(n)+'   '+str(round(n/30,3)),fill='white',stroke_width=1,stroke_fill='black')
  sheet.paste(tile,(j%cols*w,j//cols*h))
 sheet.save(TMP/'capital'/(name+'.jpg'),quality=95)
 print(name,np.percentile(dt,[25,50,90])*1000,flush=True)
