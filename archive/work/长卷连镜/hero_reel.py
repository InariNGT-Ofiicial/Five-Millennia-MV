"""Hard cuts on original verse boundaries, with brief de-clicks. The full cut is untouched."""
from finish import *
from gallery import show,frame
import av
RANGES=[(12.37,18.52),(29.67,35.94),(51.37,57.58),(90.06,100.75),(150.57,178.49)]
def excerpt():
 args=['-xerror'];graph=[];duration=0
 for i,(a,b) in enumerate(RANGES):
  start=round(a*30);n=round(b*30)-start
  args.extend(['-ss',f'{start/30:.8f}','-threads',2,'-t',f'{n/30+.12:.8f}','-i',mp4])
  vf=[f'trim=end_frame={n}','setpts=PTS-STARTPTS','scale=1280:720:flags=lanczos']
  af=[f'atrim=end_sample={n*1600}','asetpts=PTS-STARTPTS','afade=in:d=0.016',f'afade=out:st={n/30-.036:.7f}:d=0.035']
  graph+=[f'[{i}:v]'+','.join(vf)+f'[v{i}]',f'[{i}:a]'+','.join(af)+f'[a{i}]']
  duration+=n
 graph.append(''.join(f'[v{i}][a{i}]' for i in range(len(RANGES)))+f'concat=n={len(RANGES)}:v=1:a=1[v][a]')
 dest=OUT/'连镜版·选段.mp4'
 run([*args,'-filter_complex_threads',3,'-filter_complex',';'.join(graph),'-map','[v]','-map','[a]',
      '-c:v','libx264','-threads',6,'-crf',17,'-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709',
      '-color_trc','bt709','-color_primaries','bt709','-c:a','aac','-b:a','224k','-movflags','+faststart',dest],BASE)
 with av.open(str(dest)) as c:
  assert c.streams.video[0].frames==duration
  assert abs(float(c.streams.audio[0].duration*c.streams.audio[0].time_base)-duration/30)<.025
 print(dest,duration,round(duration/30,2),flush=True)
def board():
 cuts=[(14.32,'精卫衔石'),(15.53,'东海波心'),(16.53,'水循堤岸'),
       (33.35,'伊洛河谷'),(54.23,'崤函形胜'),(55.37,'烽火相连'),
       (91.95,'楚汉残局'),(92.47,'乌江落点'),(94.33,'江上孤舟'),
       (98.64,'汉初异姓王'),(151.82,'稚子风车'),(153.93,'折纸成花'),
       (155.86,'瓦上孤菊'),(172.50,'金甲入画'),(175.52,'花满长安')]
 show(cuts,'山川 · 王印 · 金甲',OUT/'连镜选帧.jpg',mp4,3,580)
 for t,name in [(98.64,'汉初八王印'),(172.5,'黄巢·金甲')]:
  frame(t,mp4,1920).save(OUT/(name+'.jpg'),quality=96,subsampling=0)
 frame(2.43,mp4,1440).save(OUT/'片头.jpg',quality=94)
if __name__=='__main__':
 if 'board' in sys.argv:board()
 else:excerpt()
