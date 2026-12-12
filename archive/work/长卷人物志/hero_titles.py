"""A typeset, separable editorial layer. Coordinates refer to the original 1080p composition."""
from hero_book import *
from hero_motif import badge
from writing import glyph
import random,math,cairo
from functools import lru_cache
from math import sin,cos,pi
HEADER=(HOME/'canal.ass').read_text('utf-8-sig').split('Dialogue:')[0]
def clock(t):
 n=round(t*100)
 return f'{n//360000}:{n//6000%60:02}:{n//100%60:02}.{n%100:02}'
def rgb(s):return s[4:6]+s[2:4]+s[:2]
def stone(x,y,r,n=36):
 return [(x+r*cos(i*2*pi/n),y+r*sin(i*2*pi/n)) for i in range(n)]
def arc(x,y,r,thick,a,b):
 return [(x+u*cos(a+(b-a)*j/55),y+u*sin(a+(b-a)*j/55)) for u,s in ((r,range(56)),(r-thick,range(55,-1,-1))) for j in s]
def shape(pts):
 area=sum(x*ny-y*nx for (x,y),(nx,ny) in zip(pts,pts[1:]+pts[:1]))
 if area<0:pts=pts[::-1]
 return 'm '+' l '.join(f'{round(x*4)} {round(y*4)}' for x,y in pts)
@lru_cache(None)
def word(ch,font,height):
 p,em,cx,cy=glyph(ch,font);parts=[]
 for k,y in p:
  if k==cairo.PATH_CLOSE_PATH:continue
  cmd={cairo.PATH_MOVE_TO:'m',cairo.PATH_LINE_TO:'l',cairo.PATH_CURVE_TO:'b'}[k]
  parts.append(cmd+' '+' '.join(str(round(4*height*((v-cx if j%2==0 else cy-v)/em+.55))) for j,v in enumerate(y)))
 return ' '.join(parts)
def advance(ch):return 28 if ch.isdigit() else 48 if ch=='—' else 44
def entry(s,num):
 z=s.size;mini=not s.dates;tri=s.pos in ('SHU','WEI','WU')
 reverse=s.pos in ('R','TR')
 datew=sum(map(advance,s.dates))
 namew=sum(85 if ch!='·' else 32 for ch in s.name)
 wd=max(namew+57,datew)+171
 h=128 if mini else 173
 if tri:wd=518;h=103
 x=(1920-81-wd*z if reverse else 81)
 y=115 if s.pos in ('TL','TR') else 863-h*z
 if tri:x={'SHU':505,'WEI':1033,'WU':1561}[s.pos]-wd*z/2;y=63
 x=round(x);y=round(y)
 drift=11 if reverse else -11
 lines=[]
 def emit(path,co,level=1,alpha=0,blur=0,start=0,edge=0,xy=(0,0),dur=186):
  xx=round(x+z*xy[0]);yy=round(y+z*xy[1])
  ts=rf'\move({xx+drift},{yy+2},{xx},{yy},0,{dur})\fad(80,108)'
  if tri:ts=rf'\pos({xx},{yy})\fad(114,140)'
  amount=rf'\fscx{100*z:g}\fscy{100*z:g}\1c&H{rgb(co)}&\1a&H{alpha:02X}&'
  style=rf'{{\an7\p3\shad0\bord{edge}\3c&H110D08&\3a&H50&\blur{blur}\fsp0{ts}{amount}}}'
  lines.append(f'Dialogue: {level},{clock(s.a+start)},{clock(s.b)},Vocal,{s.name},0,0,0,,{style}{path}')
 def draw(stack,*args,flip=False,**kw):
  if reverse and flip:stack=[[(wd-u,v)for u,v in row]for row in stack]
  emit(' '.join(shape(pts) for pts in stack),*args,**kw)
 def text(ch,cx,cy,size,font,co,start=0,edge=0,lv=5):
  emit(word(ch,font,size),co,level=lv,start=start,edge=edge,xy=(cx-size*.55,cy-size*.55))
 rng=random.Random(972+num)
 # The free brush end always points towards the centre of the film.
 color='102626' if mini else '121d21'
 if s.seal in ('太公','春秋','战国','西汉','清初'):color='102724'
 if s.sign in ('moon','flower','mum','crown','lotus','fan','fire','bowl','cup'):color='321716'
 if tri:color={'SHU':'103435','WU':'35251d','WEI':'401819'}[s.pos]
 bg=[(5,h*.4),(19,16),(67,6),(wd-30,0)]
 for i in range(26):
  v=3+(h-7)*i/26
  bg+=[(wd+rng.uniform(-14,33),v),(wd-rng.uniform(12,43),v+3)]
 bg.extend([(wd-31,h-5),(wd*.46,h),(53,h-6),(17,h-22)])
 if tri:bg=[(0,9),(wd-12,0),(wd,76),(wd-6,98),(19,98),(0,66)]
 draw([bg],'051118',0,45,13,flip=True)
 draw([bg],color,1,32,flip=True)
 if not tri:
  fibres=[]
  for j in range(29):
   d=rng.uniform(0,15);v=rng.uniform(7,h-7)
   fibres.append([(18+d,v+3),(wd-rng.uniform(-22,38),v-2),(wd-68,v+1)])
  draw(fibres,'eac071',1,229,flip=True)
  draw([[(81,9),(wd+11,3),(wd-4,5),(138,12)],[(74,h-8),(wd-6,h-11),(wd-52,h-8)]],'d39947',2,32,flip=True)
  # A raised ring, one bright brass edge, an interrupted second rim and ground metal.
  u,v=72,h*.5
  draw([stone(u,v,61)],'301913',2,flip=True)
  draw([stone(u,v,57)],'165156' if mini else '7f2116' if color=='321716' else '203e3b',2,flip=True)
  draw([arc(u,v,60,3.2,.07,6.26),arc(u,v,54,1.8,1.46,5.73),arc(u,v,51,2.5,-.38,1.23)],'f2be60',2,flip=True)
  draw([arc(u,v,59,4,3.63,5.43),stone(u+45,v-30,3),stone(u-12,v+51,3)],'ffe9b3',3,flip=True)
  mx=wd-u if reverse else u
  draw([[(mx+px*1.05,v+py*1.05) for px,py in q] for q in badge(s.sign)],'ffe191',3,start=.02)
  etch=[]
  for j in range(36):
   a=pi*j/18
   etch.append([(u+r*cos(a+b),v+r*sin(a+b)) for r,b in [(56,-.018),(56,.018),(49 if j%3==0 else 53,0)]])
  draw(etch,'efb568',3,48,flip=True)
  for k in (0,1,2):
   a=(k*120+num*37)*pi/180
   poly=[(u+r*cos(a+b),v+r*sin(a+b)) for r,b in [(66,0),(59,.06),(53,0),(59,-.06)]]
   draw([poly],'fff2c1',3,flip=True)
 if tri:
  draw([[(50+.88*px,54+.88*py) for px,py in q] for q in badge(s.sign)],'f8bd69',3)
  draw([[(32,94),(wd-32,90),(wd-12,93)]],'ebbc65',3)
  for j,ch in enumerate(s.name):text(ch,137+79*j,52,89,0,'ffecb4',.04,1.8)
  dx=272
  for ch in s.dates:
   if ch=='—':draw([[(dx+2,54),(dx+42,54),(dx+42,57),(dx+2,57)]],'ffe2a4',4)
   else:text(ch,dx+14,54,56,3,'ffe2a4',.05,1.2)
   dx+=advance(ch)
  return lines
 cx=(wd-122)*.5 if reverse else (wd+122)*.5
 cy=62 if mini else 57
 nx=cx-(namew+48)/2
 x0=nx+namew+7
 sh=74
 # Vermilion seal beside the name, then a second baseline in restrained small type.
 draw([[(x0-2,cy-sh/2),(x0+40,cy-sh/2-2),(x0+41,cy+sh/2),(x0,cy+sh/2+1)]],'b0351b',4,start=.055)
 draw([[(x0+1,cy-sh/2+2),(x0+37,cy-sh/2),(x0+38,cy+sh/2-3),(x0+3,cy+sh/2-1),(x0+5,cy+sh/2-2),(x0+36,cy+sh/2-5),(x0+35,cy-sh/2+2),(x0+3,cy-sh/2+4),(x0+4,cy+sh/2-2),(x0+2,cy+sh/2-1)]],'f1ae66',5,47,start=.062)
 for i,ch in enumerate(s.seal):
  text(ch,x0+19,cy+(i-(len(s.seal)-1)/2)*32,35,1,'fff1c6',.069,0,6)
 for j,ch in enumerate(s.name):
  width=85 if ch!='·' else 32
  text(ch,nx+width*.5,cy-1,96 if ch!='·' else 57,0,'ffedb5',.024+.025*j,1.65)
  nx+=width
 if not mini:
  m=max(namew+47,datew)*.5
  draw([[(cx-m-9,107),(cx+5,103),(cx+m+11,106),(cx+5,106)]],'f0b459',4,14,start=.047)
  dx=cx-datew/2
  for ch in s.dates:
   w=advance(ch)
   size=56 if ch.isdigit() or ch=='—' else 47
   if ch=='—':
    draw([[(dx+3,132),(dx+w-3,132),(dx+w-3,135),(dx+3,135)]],'ffe4af',5,start=.070)
   else:
    font=3 if ch.isdigit() else 1
    text(ch,dx+w*.5,133,size,font,'ffe4af',.070,1.7)
    if ch.isdigit():text(ch,dx+w*.5+.8,133,size,font,'ffe4af',.070,0,6)
   dx+=w
 return lines
def make():
 lines=[]
 for i,s in enumerate(STORIES):lines+=entry(s,i)
 track=HEADER+'\n'.join(lines)+'\n'
 for p in [HOME/'heroes.ass',OUT/'人物题记.ass']:p.write_text(track,encoding='utf-8-sig')
 print(len(export()),'entries /',len(lines),'layers')
if __name__=='__main__':make()
