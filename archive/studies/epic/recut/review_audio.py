import numpy as np,subprocess as sp,sys
ff=sys.argv[1]
def cmd(*args):
 return [ff,'-hide_banner','-loglevel','error',*args]
def examine(src):
 raw=sp.check_output(cmd('-t','282.15','-i',src,'-map','0:a:0','-ar','48000','-f','f32le','-'))
 f=np.abs(np.frombuffer(raw,'<f4')).reshape(-1,2)
 over=(f>1)
 print(src.split('/')[-1],f.shape,'peak',f.max(),'peak dB',round(20*np.log10(f.max()),3),'time',np.argmax(f)//2/48000.,'over',over.sum(),'fraction %',100*over.mean())
 sec=f[:282*48000].reshape(282,-1)
 print('over by sec', (sec.max(axis=1)>1).sum(),'top timestamps',np.argsort((sec>1).sum(axis=1))[-10:])
examine(sys.argv[2])
examine(sys.argv[3])
filt=sp.check_output(cmd('-t','282.2','-i',sys.argv[3],'-map','0:a:0','-af','volume=-6.5dB','-ar','48000','-c:a','aac','-b:a','320k','-f','adts','-'))
res=sp.run([ff,'-hide_banner','-nostats','-loglevel','info','-i','pipe:0','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],input=filt,capture_output=True)
print('trial only -6.5dB',res.stderr.decode(errors='replace')[-435:])