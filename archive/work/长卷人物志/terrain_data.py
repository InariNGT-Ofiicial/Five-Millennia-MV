"""Optional data refresh. Only a numeric elevation matrix is needed for the offline renderer."""
import io,math,os,concurrent.futures,urllib.request,time
from pathlib import Path
from PIL import Image
import numpy as np
BASE=Path(__file__).resolve().parent
CACHE=Path(os.environ.get('WOOD_TEMP',r'render/history/epic/recut/people'))/'dem'
Z=8
XX=range(205,215);YY=range(99,107)
def mercator(lon,lat):
 return ((np.asarray(lon)+180)/360*256-min(XX))*256, ((1-np.arcsinh(np.tan(np.deg2rad(lat)))/math.pi)*128-min(YY))*256
def download(pair):
 x,y=pair
 f=CACHE/f'{x}-{y}.png'
 if f.exists() and f.stat().st_size>42:return
 err=''
 for h in ('s3.amazonaws.com/elevation-tiles-prod','elevation-tiles-prod.s3.amazonaws.com','s3.us-east-1.amazonaws.com/elevation-tiles-prod'):
  try:
   with urllib.request.urlopen(f'https://{h}/terrarium/{Z}/{x}/{y}.png',timeout=15) as stream:
    raw=stream.read()
   if Image.open(io.BytesIO(raw)).size!=(256,256):raise ValueError('Unexpected tile size')
   f.write_bytes(raw);return
  except Exception as e:err=e
 raise IOError((x,y,str(err)))
if __name__=='__main__':
 CACHE.mkdir(exist_ok=True,parents=True)
 with concurrent.futures.ThreadPoolExecutor(max_workers=9) as pool:
  for i,_ in enumerate(pool.map(download,[(x,y) for y in YY for x in XX])):
   if i%10==0:print('height tiles',i+1,flush=True)
 dem=np.empty((256*len(YY),256*len(XX)),np.int16)
 for j,y in enumerate(YY):
  for i,x in enumerate(XX):
   arr=np.array(Image.open(CACHE/f'{x}-{y}.png'),np.float32)
   h=arr[:,:,0]*256+arr[:,:,1]+arr[:,:,2]/256-32768
   dem[256*j:256*j+256,256*i:256*i+256]=np.rint(h)
 print(dem.shape,dem.min(),dem.max(),mercator(112.45,34.68),mercator(119.43,32.4))
 np.savez_compressed(BASE/'relief.npz',metres=dem)
