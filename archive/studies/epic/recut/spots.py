import sys,os
sys.path.insert(0,'work/长卷连镜')
from epic import *
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import io
times=list(map(float,sys.argv[4:]))
ncol,width=int(sys.argv[2]),int(sys.argv[3]);height=round(width*9/16)
def serve(t):
 f=round(t*30)
 piece,_,start,_=next(x for x in PARTS if x[2]<=f<x[3])
 path=PIECES/(piece+'.mp4')
 vf=f'setpts=PTS+{f}/30/TB,ass=folios.ass,ass=heroes.ass,ass=full.ass,scale={width}:{height}'
 data=subprocess.check_output([str(FF),'-v','error','-threads','2','-ss',f'{(f-start)/30:.6f}','-i',str(path),'-filter_threads','1','-vf',vf,'-frames:v','1','-fps_mode','passthrough','-c:v','mjpeg','-q:v','2','-threads','1','-f','image2pipe','pipe:1'],cwd=BASE)
 return Image.open(io.BytesIO(data))
out=Image.new('RGB',((width+2)*ncol,(height+2)*math.ceil(len(times)/ncol)),'#d5ce98')
with ThreadPoolExecutor(3) as pool:
 for i,im in enumerate(pool.map(serve,times)):
  out.paste(im,((i%ncol)*(width+2),(i//ncol)*(height+2)))
out.save(TMP/(sys.argv[1]+'.jpg'),quality=94)