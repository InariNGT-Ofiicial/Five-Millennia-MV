"""Marginalia printed separately from the lyric track. Geometry lives on the 1920x1080 gate."""
from finish import *
from sources import PAGES,EXTRA,url
from writing import glyph
import random
from html import escape

def paint():
 script=(BASE/'canal.ass').read_text('utf-8-sig').split('Dialogue:')[0]
 lines=[]
 def entry(layer,start,end,position,paint,body,up=90,down=124):
  x,y=position
  moves=rf'\move({x},{y-8},{x},{y},0,190)\fad({up},{down})'
  style=rf'{{\an7\bord0\shad0\fsp0{moves}{paint}}}'
  lines.append(f'Dialogue: {layer},{clock(start)},{clock(end)},Vocal,,0,0,0,,{style}{body}')
 def poly(a,b,x,y,points,color,level=0,opa=0,fog=0):
  body='m '+' l '.join(f'{round(px)} {round(py)}' for px,py in points)+' c'
  entry(level,a,b,(x,y),rf'\p1\blur{fog}\1c&H{color}&\1a&H{opa:02X}&',body)
 def glyph_ass(ch,face,h):
  # Preserve the same brush outlines in libass as in the other engraved titles.
  obj,em,cx,cy=glyph(ch,face)
  parts=[]
  for step,pts in obj:
   if step==cairo.PATH_CLOSE_PATH:continue
   k={cairo.PATH_MOVE_TO:'m',cairo.PATH_LINE_TO:'l',cairo.PATH_CURVE_TO:'b'}[step]
   vals=[round(4*(h/em*(v-cx if i%2==0 else cy-v)+h*.55)) for i,v in enumerate(pts)]
   parts.append(k+' '+' '.join(map(str,vals)))
  return ' '.join(parts)
 def mark(a,b,x,y,ch,font,size,hue,layer,edge):
  entry(layer,a,b,(int(x-.55*size),int(y-.55*size)),rf'\p3\1c&H{hue}&\bord{edge}\3c&H16101A&\3a&H58&',glyph_ass(ch,font,size),80,128)
 for ix,(a,b,side,era,quote,title,link,kind,note) in enumerate(PAGES):
  if not side:continue # already engraved on the barge scene
  tiny=ix in (0,1,2)
  x=126 if side==1 else 1794
  y=102
  r=random.Random(816+ix)
  script_size=round(min(79 if tiny else 96,603/len(quote)))
  stride=round(script_size*.98)
  hh=max(290,43+stride*len(quote));ww=round(script_size*.63)
  sx=x+side*(ww+30);sy=y+15
  # Shade the silk. Frayed ends and alternating bristles use a fixed seed.
  shade='1D194E' if kind=='史传' else '302412'
  points=[(0,1),(2*ww,0),(2*ww-2,hh-34)]
  for i in range(2*ww,0,-4):points.extend([(i,hh+r.randrange(-7,24)),(i-2,hh-r.randrange(2,22))])
  points.append((0,hh-20))
  poly(a,b,x-ww-7,y-5,points,'130D05',0,44,15)
  poly(a,b,x-ww,y,points,shade,1,19)
  for j in range(5):
   off=r.randint(1,ww*2-11)
   poly(a,b,x-ww+off,y,[(0,0),(10,0),(7,hh+13),(5,hh-42)],'5157B6',1,200)
  poly(a,b,x-ww+5,y+6,[(0,hh-19),(0,0),(2*ww-10,0),(2*ww-10,hh-19),(2*ww-12,hh-37),(2*ww-12,2),(2,2),(2,hh-60)],'629CC7',2,12)
  for j,ch in enumerate(quote):
   mark(a+.045+.032*j,b,x,y+22+stride*(j+.5),ch,0,script_size,'A5DFFF',5,1.6)
  # One red seal names the era. A narrower column identifies the actual source.
  hh2=18+len(era)*35
  poly(a,b,sx-24,sy-7,[(0,0),(48,1),(49,hh2),(1,hh2-1)],'1227A4',2,0)
  poly(a,b,sx-21,sy-4,[(0,hh2-7),(0,0),(42,0),(42,hh2-7),(40,hh2-7),(40,2),(2,2),(2,hh2-8)],'77B2F5',3,55)
  for j,ch in enumerate(era):mark(a,b,sx,sy+19+j*35,ch,1,36,'C8EBFF',4,0)
  sy+=hh2+9;length=sum(16 if ch=='·' else 39 for ch in title)
  poly(a,b,sx-24,sy-12,[(0,0),(48,1),(46,length+18),(1,length+14)],'161007',2,86,6)
  for j,ch in enumerate(title):
   adv=16 if ch=='·' else 39
   mark(a+.09,b,sx,sy+adv*.5,ch,2,37 if adv>20 else 30,'B6E6FF',4,2.8)
   sy+=adv
  poly(a,b,sx-4,sy+7,[(4,0),(9,7),(5,13),(0,7)],'619BEF',3)
 assert all(len(q)<=8 and not (t2<t1+1.6) for t1,t2,_,__,q,*_ in PAGES)
 assert all(v[1]<=w[0] for v,w in zip(PAGES,PAGES[1:]))
 track=script+'\n'.join(lines)+'\n'
 (BASE/'folios.ass').write_text(track,encoding='utf-8-sig')
 (OUT/'典籍题签.ass').write_text(track,encoding='utf-8-sig')
 print('inscriptions',len(PAGES),'rows',len(lines))
def ledger():
 rows=[(a,era,quote,cap,p,kind,note,'画中') for a,b,d,era,quote,cap,p,kind,note in PAGES]
 rows.extend([(*e,'延读') for e in EXTRA])
 return sorted(rows)
def notes():
 rows=['# 《上下五千年》典籍索引','','画中的大字为连续短摘，标点依竖排省略，简繁随画面统一。附列延伸阅读。点击出处可核对底本。','',
 '|时间|位置|时代|原文短摘|出处|文类|说明|','|---|---|---|---|---|---|---|']
 for a,era,quote,cap,p,kind,note,where in ledger():
  rows.append(f'|{int(a)//60:02}:{int(a)%60:02}|{where}|{era}|{quote}|[《{cap}》]({url(p)})|{kind}|{note}|')
 for path in [BASE,OUT]:(path/'典籍索引.md').write_text('\n'.join(rows)+'\n',encoding='utf8')
def roster():
 from hero_motif import badge
 from hero_book import STORIES,export
 d=export()
 for h,s in zip(d,STORIES):
  h['era']=next(name for bound,name in [(34,'神话与上古'),(71.59,'商周至战国'),(123,'秦汉至两晋'),(178,'隋唐'),(204,'宋元'),(249,'明清')] if s.a<bound)
  h['alias']=s.key+' '+{'姜尚':'姜太公 吕尚','帝辛':'纣王 商纣王','刘彻':'汉武帝','朱由检':'崇祯帝 明思宗','李世民':'唐太宗','杨广':'隋炀帝','刘邦':'汉高祖','朱元璋':'明太祖','项羽':'项籍 霸王','铁木真':'成吉思汗','胡亥':'秦二世','刘协':'汉献帝','武则天':'武曌 女皇','朱祁镇':'明英宗','赵匡胤':'宋太祖','老子':'李耳','孔子':'孔丘 仲尼','司马炎':'晋武帝'}.get(s.key,'')
  parts=['<svg viewBox="-50 -50 100 100" aria-hidden="true" fill="#fed892"><circle r="48" fill="#283f3d" stroke="#e2ad6a" stroke-width="2"/>']
  for p in badge(s.sign):
   parts.append('<path d="M'+' '.join(str(round(x,1))+','+str(round(y,1)) for x,y in p)+'Z"/>')
  h['badge']=''.join(parts)+'</svg>'
 return json.dumps(d,ensure_ascii=False)
def player():
 html=(BASE/'player.html').read_text(encoding='utf8').replace('__DATA__',json.dumps(ledger(),ensure_ascii=False)).replace('__CAST__',roster())
 (OUT/'分章试映.html').write_text(html,encoding='utf8')
def sun_paths():
 # The curves are sampled from the same de Casteljau subdivision used in solar.py.
 from solar import line_of_light,trim,hit
 tracks=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900" fill="none" stroke-linecap="round">','<title>羿 · 九道金线</title><desc>单独透明矢量图层，从全曲第 10.74 秒开始，单次时长 1.63 秒。</desc>']
 for i in range(9):
  p=line_of_light(i)
  def commands(u):
   pts=trim(p,u)
   return 'M %.3f %.3f C %.3f %.3f %.3f %.3f %.3f %.3f'%tuple(z for pt in pts for z in pt)
  a=11.366+.025*(i%3);b=hit(i)
  start=(a-10.74)/1.63;end=(b-10.74)/1.63
  times=[0]+[start+(end-start)*j/13 for j in range(14)]+[1]
  ct=';'.join(f'{k:.6f}' for k in times)
  vals=';'.join(commands(sat((t-start)/(end-start))) for t in times)
  tracks.append(f'<g id="light{i+1}"><animate attributeName="opacity" dur="1.63s" repeatCount="indefinite" keyTimes="0;{start:.6f};{start+.009:.6f};{end+.026:.6f};{end+.127:.6f};1" values="0;0;1;1;0;0"/>')
  for w,col,alpha in [(28,'f76a10',.18),(10,'ffcc62',.73),(3.8,'fff6bc',1)]:
   thickness=w*(1.4 if i==3 else .95)
   tracks.append(f'<path d="{commands(1)}" stroke="#{col}" stroke-width="{thickness:.2f}" stroke-opacity="{alpha}"><animate attributeName="d" values="{vals}" keyTimes="{ct}" dur="1.63s" repeatCount="indefinite"/></path>')
  tracks.append('</g>')
 tracks.append('</svg>')
 (OUT/'后羿·九道金线.svg').write_text('\n'.join(tracks),encoding='utf8')
if __name__=='__main__':
 from inscription_ink import title_svg
 paint();notes();player();sun_paths();title_svg(OUT/'上下五千年·片名分笔稿.svg')
