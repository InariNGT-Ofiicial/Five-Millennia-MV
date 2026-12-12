import numpy as np,subprocess,sys
def audio(t,d):
 return np.frombuffer(subprocess.check_output([sys.argv[1],"-loglevel","error","-ss",str(t),"-i",sys.argv[2],"-t",str(d),"-vn","-ac","1","-ar","48000","-f","f32le","-"]),np.float32)
def stats(start,end,inc=.01):
 x=audio(start-.01,end-start+.03)
 def sp(t):
  y=x[round(t*48000):round(t*48000)+960]
  P=abs(np.fft.rfft(y*np.hanning(len(y))))/240
  b=np.array([np.linalg.norm(P[i:j]) for i,j in [(0,5),(5,16),(16,46),(46,100),(100,200),(200,300)]])
  return (20*np.log10(b+1.e-9)).round().astype(int)
 print('time     0-.25  .25-.8 .8-2.3 2.3-5 5-10 10-15 kHz')
 for d in np.arange(0,end-start,inc):
  print('%7.3f'%(start+d), ''.join('%5d'%v for v in sp(d)))
stats(160.86,161.36)
stats(161.38,161.64,.02)