import av,hashlib,sys,os
import numpy as np
from scipy.signal import correlate
from pathlib import Path
import subprocess as sp
def hashvid(fn):
 with av.open(fn) as c:
  st=c.streams.video[0]
  hashes=[(p.pts,p.dts,hashlib.md5(bytes(p)).digest()) for p in c.demux(st) if p.size>0]
  assert len(hashes)==8466
  return hashes
ref=hashvid(sys.argv[2]);live=hashvid(sys.argv[3]);assert live==ref
print('all 8466 video packets & timestamps unchanged')
def decode(p):
 return np.frombuffer(sp.check_output([sys.argv[1],'-v','error','-i',p,'-map','0:a:0','-ar','12000','-ac','1','-f','f32le','-']),np.float32)
a,b=map(decode,sys.argv[2:4])
for t in [3,52,95,122,166,214,247,271]:
 i=t*12000;j=i+120000
 print(t,np.argmax(correlate(b[i-100:j+100],a[i:j],'valid'))-100)
