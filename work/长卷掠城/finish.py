"""Join shots by integer frame count. The master song is always continuous."""
from epic import *
import re
from score import LINES
from fractions import Fraction
FP=FF.with_name('ffprobe.exe')
TITLE='上下五千年·掠城版'
mp4=OUT/(TITLE+'.mp4')
clean=OUT/(TITLE+'·无歌词.mp4')
WORDS='盘古 女娲 炎黄 人烟 仓颉 射日 精卫 有志 大禹 三过 共工 擎天 通天 路 一步 记录 谢幕 历史 尧舜 麻桑 四海八荒 残光 人皇 鹿台 高墙 两行 姜太公 周 八百年 春秋 回眸 烽火 理由 温柔 春秋战国 战火 诸子 圣贤 老子 孔子 百家 黄土 越王剑 立木 完璧 离骚 同文 长城 第一人 神 千古 二世 长生 举国 王侯将相 不懂 霸王 高 隔了夜 楚河汉界 乌江 妾 咸阳 八个 高墙 刀剑 儒术 丝绸 冠军侯 司马 大汉 窃国 世人 傀儡 三分 烈酒 三人 乾坤 八王之乱 南北 易子而换 长叹 运河 科举 劳民伤财 还大 玄武门 刀剑 血两行 大唐 女皇 儿郎 无字碑 功与过 安史 生死 歌谣 黄巢 九月八 百花杀 长安 黄金甲 黄袍 杯酒 当年 忠义 靖康 唾 尽忠报国 过 将军 分毫 莫须有 罪 铁蹄 白发 佳话 万国 乞丐 山河 英雄 刀斧 土木之变 盛世 粉身碎骨 飞雪 一人 群臣 祖上 国门 四方 坚定 棋局 当局者 红颜 传言 名利 百年 三藩 台湾 高山 闭关 锁国 清风 鸿鹄 中华 盘古 别过 颜色 你我 华厦 礼仪 东方 中央 阳光 前人 骄傲 荣耀 五千年 未言 沧海桑田 你我 炎黄 骨血 热血 一笔乾坤'.replace('华厦','华夏').split()
def check_output(cmd):return subprocess.check_output(list(map(str,cmd)),encoding='utf8').strip()
def run(args,cwd=TMP):
 subprocess.run(list(map(str,[FF,'-loglevel','error','-y',*args])),cwd=cwd,check=True)
def clock(t):
 n=round(t*100);return f'0:{n//6000:02d}:{n//100%60:02d}.{n%100:02d}'
def subs():
 if not all(t for _,t in LINES):raise SystemExit("请先设置 MV_LRC 或在源码旁放入匹配的 song.lrc。试渲染不依赖歌词。")
 assert len(WORDS)==len(LINES),(len(WORDS),len(LINES))
 cue=[float(t)-.085 for t,_ in LINES]+[279.42]
 cue[78:87]=[122.525,123.855,125.505,127.064,128.655,130.183,131.716,133.295,134.94]
 cue[98:102]=[155.19,160.34,166.08,171.27]
 header=(BASE/'canal.ass').read_text(encoding='utf-8-sig').split('Dialogue:')[0]
 body=[]
 for i,((_,s),word) in enumerate(zip(LINES,WORDS)):
  if i==2:s=s.replace('战了在','站在了')  # 听校，仅修改时间轴，不动 LRC 原件。
  if i==26:s=s.replace('上勾','上钩')
  if word not in s:print('text',i,s,word);word=s[-2:]
  a=cue[i];b=cue[i+1]-.014
  if i==101:b=177.32
  elif i!=165 and i not in range(98,102) and b-a>2.08:b=a+2.05
  cx=1498 if i in (80,81) else 960
  large=98<=i<102
  base,em=(77,85) if large else (64,73)
  phrase=s.replace(word,r'{\1c&H9BD9FF&\fs'+str(em)+'}'+word+r'{\1c&HF0F7FF&\fs'+str(base)+'}',1)
  for layer in [0,1]:
   y=(940 if layer else 944)+(46 if i==25 else 0)
   soft=r'\blur0.35' if layer else r'\blur10\1a&HFF&\3a&H45&\bord8\shad0'
   dur=360 if large else 170
   fade=r'\fad(195,175)' if large else (r'\fad(33,33)' if b-a<1 else r'\fad(59,55)')
   mark=r'{\an5\fs'+str(base)+rf'\move({cx},{y},{cx},{y-16},0,{dur})'+soft+fade+'}'
   body.append(f'Dialogue: {layer},{clock(a)},{clock(b)},Vocal,,0,0,0,,{mark}{phrase}')
 (BASE/'full.ass').write_text(header+'\n'.join(body)+'\n',encoding='utf-8-sig')
 (OUT/'山河长卷·可编辑字幕.ass').write_bytes((BASE/'full.ass').read_bytes())
 print('lines',len(cue)-1,'last end',cue[-1])
def manifest(limit=0):
 cuts=PARTS[:limit or None];rows=['ffconcat version 1.0']
 for id,g,start,end in cuts:
  part=PIECES/(id+'.mp4')
  m=json.loads(part.with_suffix('.json').read_text())
  assert m['start']==start and m['end_exclusive']==end and m['size']==part.stat().st_size
  rows.extend([f"file 'scenes/{id}.mp4'",f"duration {(end-start)/30:.9f}"])
 path=TMP/('timeline'+str(limit)+'.ffconcat');path.write_text('\n'.join(rows)+'\n',encoding='utf8')
 return path,cuts[-1][-1]
def join(limit=0):
 lst,num=manifest(limit)
 audio=Path(os.environ.get('MV_SONG',AUDIO)).resolve()
 target=TMP/f'check{limit}.mp4' if limit else clean
 run(['-f','concat','-safe','0','-i',lst,'-i',audio,'-map','0:v','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-af',f'aresample=48000,volume=-8dB,apad,atrim=end_sample={num*1600}'+('' if limit else ',afade=t=out:st=281.93:d=0.25'),'-metadata','title='+TITLE,'-movflags','+faststart',target])
 print('assembled',num,'frames',target,target.stat().st_size)
 return target
def screener():
 dest=OUT/'全曲试看.mp4'
 run(['-xerror','-threads','4','-i',mp4,'-filter_threads','3','-vf','scale=960:540:flags=lanczos','-map','0:v','-map','0:a','-c:v','libx264','-preset','veryfast','-crf','23','-maxrate','2050k','-bufsize','4100k','-threads','7','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:a','aac','-b:a','160k','-movflags','+faststart','-metadata','title='+TITLE,dest],BASE)
 print('review',dest,dest.stat().st_size)
def lyrics(limit=0):
 src=TMP/f'check{limit}.mp4' if limit else clean
 dest=TMP/f'preview{limit}.mp4' if limit else mp4
 filters='ass=folios.ass,ass=heroes.ass,ass=full.ass'+(',scale=960:540' if limit else '')
 run(['-xerror','-threads','4','-i',src,'-filter_threads','2','-vf',filters,'-map','0:v','-map','0:a','-c:v','libx264','-crf','18' if limit else '16','-preset','veryfast','-threads','10','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:a','copy','-movflags','+faststart','-metadata','title='+TITLE,dest],BASE)
 print('with lyrics',dest,dest.stat().st_size)
if __name__=='__main__':
 n=next((int(x) for x in sys.argv[1:] if x.isdigit()),0)
 if 'subs' in sys.argv:
  subs()
  from folios import paint,notes
  paint();notes()
  from hero_titles import make
  make()
 if 'join' in sys.argv:join(n)
 if 'lyrics' in sys.argv:lyrics(n)
 if 'review' in sys.argv:screener()
