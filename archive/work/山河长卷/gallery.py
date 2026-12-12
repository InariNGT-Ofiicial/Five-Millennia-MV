"""Selected frames from the final encodes. No replacement illustrations."""
from finish import *
from PIL import ImageDraw, ImageFont
import av
CAST=[
(5.73,'捏土造人'),(7.88,'黄河双雄'),(10.00,'四目造字'),(17.13,'逆流而行'),
(47.65,'深宫回眸'),(60.8,'竹院问礼'),(70.61,'汨罗辞章'),(91.91,'楚汉分界'),
(95.84,'乌江别影'),(98.29,'关中封王'),(126.08,'南渡母子'),(133.37,'河岸纤夫'),
(142.4,'花钿与金簪'),(151.89,'长街风车'),(172.48,'长安行人'),(187.23,'风雪桥头'),
(199.46,'漠北长风'),(215.53,'京师守城'),(231.13,'帘下团扇'),(265.19,'今日少年')]
SCENERY=[
(3.87,'天地初开'),(13.62,'东海风浪'),(29.60,'陶火与炊烟'),(41.81,'渭水垂钓'),
(53.97,'诸侯列旗'),(69.95,'完璧归赵'),(86.75,'烽夜举火'),(106.47,'河西驼铃'),
(124.73,'衣冠南渡'),(127.96,'河洛地势'),(129.39,'穿云入水'),(132.64,'纤绳牵舟'),
(146.15,'乾陵石阶'),(158.84,'瓦上孤菊'),(168.55,'朱雀大街'),(180.34,'席间酒盏'),
(202.64,'草原营帐'),(205.13,'廊下空碗'),(211.88,'居庸山路'),(221.04,'煤山回望'),
(224.91,'燕山与渤海'),(227.87,'棋盘落子'),(238.37,'海峡乘风'),(246.37,'鸿鹄凌云'),
(255.86,'水乡揖礼'),(261.94,'浦江两岸'),(270.91,'纸上架桥'),(279.23,'落笔乾坤')]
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
 say(WW-36,51,'上下五千年    /    山河长卷',25,'#d0ad72','STKAITI','rm')
 d.line((30,88,WW-31,88),fill='#856e4a')
 for j,(t,descr) in enumerate(rows):
  x=30+(w+12)*(j%cols);y=108+(h+57)*(j//cols)
  art.paste(frame(t,source,w),(x,y))
  say(x+3,y+h+24,f'{int(t)//60:02}:{int(t)%60:02}',20,'#c18c52','georgia')
  say(x+75,y+h+23,descr,25,'#ebd5ac')
 art.save(filename,quality=94,subsampling=0)
 print(filename)
if __name__=='__main__':
 src=clean if 'final' in sys.argv else None
 if 'qa' in sys.argv:
  times=[1.6,6.97,17.2,26.75,40.14,61.2,75.17,91.83,95.63,116.23,123.33,126.2,127.97,129.35,132.94,151.07,158.57,168.3,177.11,184.12,196.13,202.74,208.39,212.01,221.15,224.9,235.3,246.57,255.88,261.58,266.02,271.11,276.85,278.24,279.22,283.3]
  show([(t,str(t)) for t in times],'歌词时序',TMP/'lyric-check.jpg',mp4,w=372)
 else:
  show(CAST,'人物对照',OUT/'人物对照.jpg',src)
  show(SCENERY,'时空分镜',OUT/'时空分镜.jpg',src)
  frame(1.63,src,1440).save(OUT/'片头.jpg',quality=94)
