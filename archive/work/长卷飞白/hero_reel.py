"""Hard cuts on original verse boundaries, with brief de-clicks. The full cut is untouched."""
from finish import *
from gallery import show,frame
import av
RANGES=[(0,4.8),(73.067,80.4),(134.9,141.034),(155,178.3),(216.967,226.20),(241.6,247.967)]
PICKUPS=[(155,166.03),RANGES[-1]]
def excerpt(ranges,dest):
 args=['-xerror'];graph=[];duration=0
 for i,(a,b) in enumerate(ranges):
  start=round(a*30);n=round(b*30)-start
  args.extend(['-ss',f'{start/30:.8f}','-threads',2,'-t',f'{n/30+.12:.8f}','-i',mp4])
  vf=[f'trim=end_frame={n}','setpts=PTS-STARTPTS','scale=1280:720:flags=lanczos']
  af=[f'atrim=end_sample={n*1600}','asetpts=PTS-STARTPTS','afade=in:d=0.016',f'afade=out:st={n/30-.036:.7f}:d=0.035']
  graph+=[f'[{i}:v]'+','.join(vf)+f'[v{i}]',f'[{i}:a]'+','.join(af)+f'[a{i}]']
  duration+=n
 graph.append(''.join(f'[v{i}][a{i}]' for i in range(len(ranges)))+f'concat=n={len(ranges)}:v=1:a=1[v][a]')
 run([*args,'-filter_complex_threads',3,'-filter_complex',';'.join(graph),'-map','[v]','-map','[a]',
      '-c:v','libx264','-threads',6,'-crf',17,'-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709',
      '-color_trc','bt709','-color_primaries','bt709','-c:a','aac','-b:a','224k','-movflags','+faststart',dest],BASE)
 with av.open(str(dest)) as c:
  assert c.streams.video[0].frames==duration
  assert abs(float(c.streams.audio[0].duration*c.streams.audio[0].time_base)-duration/30)<.025
 print(dest,duration,round(duration/30,2),flush=True)
def board():
 cuts=[(1.42,'云间龙首'),(2.53,'飞白题名'),(3.83,'开天之前'),
       (76.88,'天门将启'),(77.55,'秦印独悬'),(78.46,'落印'),
       (138.60,'血入长廊'),(139.66,'出暗见明'),(140.78,'盛世大唐'),
       (161.067,'含苞'),(161.10,'开字起音'),(161.20,'金菊满幅'),
       (171.08,'花心接肩甲'),(172.50,'黄巢入长安'),(174.08,'金菊掠镜'),
       (220.54,'万家灯火'),(222.43,'煤山落叶'),(223.54,'京师一点'),
       (244.44,'清风'),(245.49,'纸上开天'),(247.01,'前途似海')]
 show(cuts,'天门 · 长安 · 煤山',OUT/'飞白选帧.jpg',mp4,3,580)
 for t,name in [(78.46,'落秦印'),(98.64,'汉初八王印'),(140.78,'盛世大唐'),(172.5,'黄巢·金甲')]:
  frame(t,mp4,1920).save(OUT/(name+'.jpg'),quality=96,subsampling=0)
 frame(2.53,mp4,1920).save(OUT/'片头.jpg',quality=96,subsampling=0)
if __name__=='__main__':
 if 'board' in sys.argv:board()
 else:
  excerpt(PICKUPS,OUT/'菊开与清风·选段.mp4')
  excerpt(RANGES,OUT/'飞白版·选段.mp4')
