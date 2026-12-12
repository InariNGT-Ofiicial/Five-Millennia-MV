"""Hard cuts on original verse boundaries, with brief de-clicks. The full cut is untouched."""
from finish import *
from gallery import show,frame
import av
RANGES=[(46.66,52.93),(59.12,62.15),(65.29,71.59),(93.18,96.32),(116.38,122.48),
        (141.17,144.25),(190.68,196.88),(229.40,232.48)]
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
 dest=OUT/'人物题记·选段.mp4'
 run([*args,'-filter_complex_threads',3,'-filter_complex',';'.join(graph),'-map','[v]','-map','[a]',
      '-c:v','libx264','-threads',6,'-crf',17,'-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709',
      '-color_trc','bt709','-color_primaries','bt709','-c:a','aac','-b:a','224k','-movflags','+faststart',dest],BASE)
 with av.open(str(dest)) as c:
  assert c.streams.video[0].frames==duration
  assert abs(float(c.streams.audio[0].duration*c.streams.audio[0].time_base)-duration/30)<.025
 print(dest,duration,round(duration/30,2),flush=True)
def board():
 cuts=[(13.85,'衔石入海'),(41.56,'渭水垂钓'),(47.56,'烽火回眸'),(60.96,'竹院问礼'),(69.17,'完璧归赵'),(70.78,'江畔行吟'),
       (94.1,'乌江诀别'),(95.64,'月下叠影'),(118.05,'三分天下'),(142.46,'花钿锦袖'),(179.42,'陈桥黄袍'),(194.98,'急诏还朝'),
       (199.44,'漠北白发'),(216.33,'风雪京师'),(231.27,'团扇传言')]
 show(cuts,'人物题记',OUT/'人物题记选帧.jpg',mp4,3,580)
 frame(2.43,mp4,1440).save(OUT/'片头.jpg',quality=94)
if __name__=='__main__':
 if 'board' in sys.argv:board()
 else:excerpt()
