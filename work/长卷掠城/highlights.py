"""Keep the opening and Chang'an on their original preview clock. Append the ending."""
from finish import *
def reel(source, ending=True):
 shots=[(0,281),(4656,696)]
 if ending:shots.append((8106,360))
 args=['-xerror']
 graph=[]
 for i,(frame,size) in enumerate(shots):
  args.extend(['-threads','3','-ss',str(frame/30),'-i',source])
  vf=[f'trim=end_frame={size}']
  if source==clean:vf+=['setpts=PTS-STARTPTS+'+str(frame)+'/30/TB','ass=folios.ass,ass=full.ass']
  vf+=['setpts=PTS-STARTPTS','scale=1280:720:flags=lanczos']
  af=[f'atrim=end_sample={size*1600}','asetpts=PTS-STARTPTS']
  if i:af.append('afade=in:d=0.12')
  if i<2:
   vf.append(['fade=out:st=9.15:d=0.21','fade=out:st=22.84:d=0.34'][i])
   af.append(['afade=out:st=9.18:d=0.18','afade=out:st=22.75:d=0.44'][i])
  graph+=[f'[{i}:v]'+','.join(vf)+f'[v{i}]',f'[{i}:a]'+','.join(af)+f'[a{i}]']
 graph.append(''.join(f'[v{i}][a{i}]' for i in range(len(shots)))+f'concat=n={len(shots)}:v=1:a=1[v][a]')
 dest=TMP/('lead2.mp4' if ending else 'repaired.mp4')
 run([*args,'-filter_complex_threads',3,'-filter_complex',';'.join(graph),'-map','[v]','-map','[a]','-c:v','libx264','-threads','7','-crf',18,'-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',dest],BASE)
 frames=int(check_output([FP,'-v','error','-select_streams','v:0','-show_entries','stream=nb_frames','-of','csv=p=0',dest]))
 assert frames==sum(n for _,n in shots),frames
 import shutil
 name='片头花海与收尾.mp4' if ending else '片头与花海.mp4'
 shutil.copyfile(dest,OUT/name)
 print(name,frames)
def flowercut():
 # Lead the sung phrase by half a second and stop at the next scene.
 start,end=4795,5355
 dest=TMP/'chang_an.mp4'
 run(['-xerror','-threads',4,'-ss',str(start/30),'-i',mp4,'-filter_threads',2,
      '-vf','trim=end_frame=560,fade=out:st=18.39:d=0.26',
      '-af','atrim=end_sample=896000,afade=in:d=0.11,afade=out:st=18.28:d=0.37',
      '-c:v','libx264','-crf',16,'-preset','veryfast','-threads',8,'-pix_fmt','yuv420p',
      '-c:a','aac','-b:a','256k','-movflags','+faststart',dest],BASE)
 n=int(check_output([FP,'-v','error','-select_streams','v:0','-show_entries','stream=nb_frames','-of','csv=p=0',dest]))
 assert n==end-start,n
 import shutil
 shutil.copyfile(dest,OUT/'菊满长安.mp4')
 print('菊满长安',n)
def myth():
 # Keep the song clock intact for reviewing the whole overture.
 dest=OUT/'开天至建木·神话段.mp4'
 run(['-xerror','-threads',4,'-i',clean,'-filter_threads',2,
      '-vf','trim=end_frame=843,ass=folios.ass,ass=full.ass,fade=out:st=27.85:d=0.24',
      '-af','atrim=end_sample=1348800,afade=out:st=27.77:d=0.32',
      '-c:v','libx264','-crf',17,'-preset','veryfast','-threads',6,'-pix_fmt','yuv420p',
      '-c:a','aac','-b:a','256k','-movflags','+faststart',dest],BASE)
 print(dest)
def opening():
 dest=OUT/'龙起开天·片头.mp4'
 run(['-xerror','-threads',3,'-i',mp4,'-filter_threads',2,
     '-vf','trim=end_frame=281,scale=1280:720:flags=lanczos,fade=out:st=9.16:d=0.20',
     '-af','atrim=end_sample=449600,afade=out:st=9.15:d=0.21',
     '-c:v','libx264','-threads',6,'-crf',17,'-preset','veryfast','-pix_fmt','yuv420p',
     '-c:a','aac','-b:a','224k','-movflags','+faststart',dest],BASE)
 print(dest)
if __name__=='__main__':
 opening()
 myth()
 if 'myth' in sys.argv:raise SystemExit(0)
 flowercut()
 for end in [True,False]:reel(clean,end)
