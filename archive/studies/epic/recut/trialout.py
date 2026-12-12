import sys,subprocess as sp
ff,src=sys.argv[1:]
for db in [8,8.5]:
 f='aresample=48000,volume=-%sdB,apad,atrim=end_sample=13545600,afade=t=out:st=281.93:d=0.25'%db
 a=sp.check_output([ff,'-hide_banner','-v','error','-i',src,'-map','0:a:0','-af',f,'-ar','48000','-c:a','aac','-b:a','256k','-f','adts','-'])
 out=sp.run([ff,'-hide_banner','-nostats','-loglevel','info','-i','pipe:0','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],input=a,capture_output=True)
 print(db,out.stderr.decode(errors='replace').split('Summary:')[-1][:365],flush=True)
