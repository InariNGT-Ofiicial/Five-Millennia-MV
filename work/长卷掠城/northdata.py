"""Numeric Terrain Tiles for the northern gates, extending the previous relief. Optional."""
import terrain_data as td
import numpy as np
from PIL import Image
if __name__=='__main__':
 td.CACHE.mkdir(exist_ok=True,parents=True)
 pairs=[(x,y) for y in range(94,100) for x in range(207,215)]
 with td.concurrent.futures.ThreadPoolExecutor(8) as pool:
  list(pool.map(td.download,pairs))
 v=np.empty((1536,2048),np.int16)
 for x,y in pairs:
  a=np.array(Image.open(td.CACHE/f'{x}-{y}.png'),dtype=np.float32)
  iy,ix=(y-94)*256,(x-207)*256
  v[iy:iy+256,ix:ix+256]=np.rint(a[:,:,0]*256+a[:,:,1]+a[:,:,2]/256-32768)
 print(v.shape,v.min(),v.max())
 np.savez_compressed(td.BASE/'north.npz',metres=v)
