"""Selected frames from the final encodes. No replacement illustrations."""
from finish import *
from PIL import ImageDraw, ImageFont
import av
SCENERY=[
(1.5,'盘龙出云'),(2.53,'长卷题名'),(3.87,'蓄力'),(4.68,'天地初开'),
(5.8,'女娲造人'),(10.22,'仓颉造字'),(11.24,'十日并出'),(11.76,'九道金线'),
(13.25,'追翼'),(14.43,'衔石'),(15.55,'东海浪起'),(22.19,'踏上建木'),
(47.65,'深宫回眸'),(70.61,'江上辞章'),(91.91,'楚汉分界'),(106.47,'河西驼铃'),
(124.73,'衣冠南渡'),(127.96,'河洛地势'),(129.39,'穿云入水'),(132.64,'纤绳牵舟'),
(137.72,'玄武门'),(146.15,'乾陵石阶'),(158.84,'瓦上孤菊'),(161.46,'盛放'),
(165.23,'花海'),(167.83,'俯瞰长安'),(169.66,'擦过屋脊'),(170.4,'长街初开'),
(172.64,'马过花海'),(174.42,'金菊满街'),(175.63,'回望长安'),(177.02,'金色坊巷'),
(202.64,'草原营帐'),(224.91,'燕山与渤海'),(238.37,'海峡乘风'),(246.37,'鸿鹄凌云'),
(264.99,'浦江车窗'),(271.35,'穿桥'),(278.5,'一笔乾坤'),(281.17,'万里河山')]
def frame(t,source=None,w=480):
 n=round(t*30)
 if source is None:
  name,_,st,_=next(cut for cut in PARTS if cut[2]<=n<cut[3])
  n-=st;source=PIECES/(name+'.mp4')
 with av.open(str(source)) as src:
  video=src.streams.video[0]
  video.thread_count=4
  seekto=round(n/(video.time_base*30))
  src.seek(seekto,stream=video,backward=True)
  for f in src.decode(video):
   if f.pts>=seekto:
    assert f.pts==seekto,(source,n,f.pts,seekto)
    return f.to_image().resize((w,round(w*9/16)),Image.Resampling.LANCZOS)
 raise RuntimeError((source,n))
def show(rows,label,filename,source=None,cols=4,w=432):
 h=round(w*9/16)
 WW=cols*(w+12)+48;HH=(h+57)*math.ceil(len(rows)/cols)+121
 art=Image.new('RGB',(WW,HH),'#0c1e21')
 d=ImageDraw.Draw(art)
 def say(x,y,s,size,col='#e4c18a',font='STKAITI',anchor='lm'):
  d.text((x,y),s,fill=col,font=ImageFont.truetype('C:/Windows/Fonts/'+font+'.ttf',size),anchor=anchor)
 d.rectangle((30,30,53,75),fill='#ae3825')
 say(42,52,'山\n河',18,'#ffe8ad','simkai','mm')
 say(76,50,label,46,'#f3d7a1','STXINGKA')
 say(WW-36,51,'上下五千年    /    掠城版',25,'#d0ad72','STKAITI','rm')
 d.line((30,88,WW-31,88),fill='#856e4a')
 for j,(t,descr) in enumerate(rows):
  x=30+(w+12)*(j%cols);y=108+(h+57)*(j//cols)
  art.paste(frame(t,source,w),(x,y))
  at_frame=round(t*30)/30
  when=f'{int(at_frame)//60:02}:{at_frame%60:05.2f}' if w>=500 else f'{int(t)//60:02}:{int(t)%60:02}'
  say(x+3,y+h+24,when,20,'#c18c52','georgia')
  say(x+(111 if w>=500 else 75),y+h+23,descr,25,'#ebd5ac')
 art.save(filename,quality=94,subsampling=0)
 print(filename)
if __name__=='__main__':
 src=mp4 if 'final' in sys.argv else None
 if 'qa' in sys.argv:
  times=[1.6,6.97,17.2,26.75,40.14,61.2,75.17,91.83,95.63,116.23,123.33,126.2,127.97,129.35,132.94,151.07,158.57,168.3,177.11,184.12,196.13,202.74,208.39,212.01,221.15,224.9,235.3,246.57,255.88,261.58,266.02,271.11,276.85,278.24,279.22,281.44]
  show([(t,str(t)) for t in times],'歌词时序',TMP/'lyric-check.jpg',mp4,w=372)
 else:
  show(SCENERY,'长卷选帧',OUT/'镜头选帧.jpg',src)
  frame(2.53,src,1920).save(OUT/'片头.jpg',quality=96,subsampling=0)
  if src:
   from sources import PAGES
   show([(t,cap) for t,cap in [(13.79,'山海经'),(19.86,'淮南子'),(36.48,'史记'),(60.88,'史记'),(117.47,'三国志'),(125.22,'晋书'),(133.76,'资治通鉴'),(142.22,'旧唐书'),(157.95,'全唐诗'),(179.75,'宋史'),(201.67,'元史'),(215.13,'明史'),(220.87,'明史'),(238.69,'清史纪事本末'),(247.06,'少年中国说')]],'典籍题签',OUT/'典籍选帧.jpg',mp4,3,512)
