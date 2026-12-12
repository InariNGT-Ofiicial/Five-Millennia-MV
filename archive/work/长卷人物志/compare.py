"""Compare original motion and audio against the current cut without touching the masters."""
from finish import *
import numpy as np
from scipy.signal import correlate
old=OUT.parent/'上下五千年'/'上下五千年·山河长卷·无歌词.mp4'
pilot=OUT.parent/'河洛穿云'/'上下五千年·河洛穿云·无字幕.mp4'
def wav(fn):
 cmd=[FF,'-loglevel','error','-i',fn,'-map','0:a:0','-ac',1,'-ar',12000,'-f','f32le','pipe:1']
 return np.frombuffer(subprocess.check_output(list(map(str,cmd))),dtype='f4')
def soundcheck():
 song=wav(old);excerpt=wav(pilot)
 start=np.argmax(correlate(song,excerpt[6000:-6000],mode='valid',method='fft'))-6000
 print('aligns to',start/12000,'video',3674/30)
 for a in range(12):
  x=excerpt[a*12000:a*12000+12000];y=song[start+a*12000:start+a*12000+12000]
  print(a,round(float(np.corrcoef(x,y)[0,1]),4),round(10*np.log10(float((x*x).mean()/(y*y).mean())),2))
def small(name,fn):
 f=TMP/(name+'-small.npy')
 if not f.exists() or f.stat().st_mtime<fn.stat().st_mtime:
  cmd=[FF,'-loglevel','error','-threads',5,'-i',fn,'-filter_threads',2,'-vf','scale=128:72:flags=area','-an','-f','rawvideo','-pix_fmt','gray','pipe:1']
  buf=subprocess.check_output(list(map(str,cmd)))
  arr=np.frombuffer(buf,'u1').reshape(-1,72,128)
  np.save(f,arr)
 return np.load(f,mmap_mode='r')
def kinetic(arr):
 win=arr[:,6:62,6:-6].astype('f4')
 slide=win-win.mean(axis=(1,2),keepdims=True)
 dy=abs(np.diff(slide,axis=0)).mean(axis=(1,2))
 return np.insert(dy,0,0)
def report(arr):
 m=kinetic(arr)
 print('part, avg. frame change, bottom quartile, median, upper, strong motion %, gaps<5')
 for k,g,x,y in PARTS:
  v=m[x+1:y]
  b=np.flatnonzero(v>=5)
  print(k,*np.round([v.mean(),*np.percentile(v,[25,50,90]),100*(v>17).mean(),max(np.diff(np.r_[-1,b,len(v)]))/30],1))
if __name__=='__main__':
 if 'new' in sys.argv:
  report(small('new',clean));raise SystemExit()
 soundcheck()
 report(small('old',old))
