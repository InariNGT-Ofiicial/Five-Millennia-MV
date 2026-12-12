from pathlib import Path
import sys,os,hashlib,re
import numpy as np, subprocess as sp, av
from scipy.signal import correlate,correlation_lags
out=Path(os.environ['MV_OUTPUT'])
main=out/'上下五千年·掠城版.mp4'
for line in (out/'SHA256.txt').read_text('utf-8-sig').splitlines():
 val,f=line.split('  ',1)
 with (out/f).open('rb') as r:assert hashlib.file_digest(r,'sha256').hexdigest()==val,f
print('verified manifest',out)
def dec(f):
 return np.frombuffer(sp.check_output([sys.argv[1],'-v','error','-i',str(f),'-map','0:a','-ac','1','-ar','12000','-f','f32le','-']),np.float32)
original=dec(main)
for file,ranges in [('骑将掠城·选段.mp4',[(166.03,178.30)]),('长安·上下对照.mp4',[(166.03,178.30)]),('掠城版·选段.mp4',[[0,4.8],[73.067,80.4],[134.9,141.034],[155,178.3],[216.967,226.2],[241.6,247.967]])]:
 clip=dec(out/file)
 idx=0; offsets=[]
 for start,end in ranges:
  a,b=round(start*30),round(end*30)
  v=original[(a+4)*400:(b-4)*400]
  w=clip[(idx+4)*400:(idx+b-a-4)*400]
  shift=correlation_lags(len(v),len(w))[np.argmax(correlate(v,w,method='fft'))]
  sim=float(np.corrcoef(v,w)[0,1])
  assert abs(shift)<4 and sim>.96,(start,shift,sim)
  offsets.append((round(start,2),int(shift),round(sim,4)))
  idx+=b-a
 print(file,'offset at 12kHz',offsets)
 with av.open(str(out/file)) as mov:
  assert sum(1 for x in mov.decode(video=0))==idx
def frames(start,end):
 with av.open(str(main)) as c:
  stream=c.streams.video[0]
  c.seek(round((start/30)/stream.time_base),stream=stream)
  for f in c.decode(stream):
   n=round(f.pts*stream.time_base*30)
   if n<start:continue
   if n>end:break
   yield n,f.to_ndarray(format='rgb24')
def size(img):
 r,g,b=np.moveaxis(img[:846].astype('int16'),-1,0)
 return int(((r>200)&(g>77)&(r>b+80)).sum())
areas=[(n,size(im)) for n,im in frames(4830,4839)]
print('gold pixels 4830-39',areas)
assert areas[3][1]>areas[2][1]*1.8 and areas[6][1]>areas[3][1]*2
def tosec(s):
 h,m,f=s.split(':')
 return int(h)*3600+int(m)*60+float(f)
times=[[tosec(z) for z in line.split(',')[1:3]] for line in (out/'典籍题签.ass').read_text('utf-8-sig').splitlines() if line.startswith('Dialogue:')]
first=min(a for a,b in times if b>=243.24)
assert not any(b>=243.24 and a<246.33 for a,b in times) and first==246.33
print('first inscription after 清风',first)
assert '黄巢' not in (out/'人物题记.ass').read_text(encoding='utf-8-sig')
assert '黄巢·不第后赋菊' in (out/'典籍索引.md').read_text(encoding='utf-8-sig')
import json
with open(out.parents[1]/'work/长卷掠城/verification.json',encoding='utf8') as f:r=json.load(f)
assert r['story_cues']==47 and r['lyric_cues']==166 and r['cold_frame_checks']==96
print('47 roles; 166 cues; 96 raw checks')
