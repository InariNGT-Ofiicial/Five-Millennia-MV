"""Woodcut stage. Coordinates are expressed on a 1600 by 900 camera gate."""
import math,random,os,sys
from pathlib import Path
from math import sin,cos,pi,exp,sqrt,atan2,hypot
from functools import lru_cache
from contextlib import contextmanager
import cairo
import numpy as np
BASE=Path(__file__).resolve().parent
TMP=Path(os.environ.get("WOOD_TEMP",r"render/history/woodcut"))
TMP.mkdir(exist_ok=True,parents=True)
FF=Path(os.environ.get('MEDIA_BIN','tools/ffmpeg/bin/'))/'ffmpeg.exe'
FPS=30
COUNT=387
K='101a1b'
D='0a171d'
M='224649'
V='477064'
W='fbebbe'
Y='edb964'
R='c43924'
A='ef482b'
TAU=pi*2
def sat(t):return min(1.,max(0.,t))
def lin(x,a=0,b=1):return sat((x-a)/(b-a))
def S(x,a=0,b=1):
 u=lin(x,a,b);return u*u*(3-2*u)
def L(a,b,t):return a+(b-a)*t
def vec(a,b,t):return tuple(L(x,y,t) for x,y in zip(a,b))
def bell(d,w):return exp(-((d/w)**2))
@lru_cache(None)
def rgb(h):
 if isinstance(h,str):return tuple(float(int(h[i:i+2],16))/255 for i in (0,2,4))
 return h
def blend(a,b,t):return vec(rgb(a),rgb(b),t)
def tint(c,h,a=1):
 if isinstance(h,cairo.Pattern):c.set_source(h)
 else:c.set_source_rgba(*rgb(h),a)
def grad(x,y,x1,y1,*stops):
 m=cairo.LinearGradient(x,y,x1,y1)
 for i,s in enumerate(stops):
  if isinstance(s,tuple) and len(s)==2:p,col=s
  else:p,col=i/(len(stops)-1),s
  m.add_color_stop_rgb(p,*rgb(col))
 return m
@contextmanager
def at(c,x=0,y=0,s=1,a=0,sy=None):
 c.save();c.translate(x,y);c.rotate(a);c.scale(s,sy if sy!=None else s)
 try:yield
 finally:c.restore()
def path(c,points):
 c.new_path();c.move_to(*points[0])
 for p in points[1:]:
  if len(p)==2:c.line_to(*p)
  else:c.curve_to(*p)
def fill(c,h,a=1):tint(c,h,a);c.fill()
def poly(c,h,pts,a=1):
 path(c,pts);c.close_path();fill(c,h,a)
def line(c,h,w,pts,a=1):
 path(c,pts);tint(c,h,a);c.set_line_width(w);c.stroke()
def box(c,h,x,y,w,l,a=1):c.rectangle(x,y,w,l);fill(c,h,a)
def oval(c,h,x,y,r,ry=None,a=1):
 with at(c,x,y,r,0,ry or r):c.arc(0,0,1,0,TAU);fill(c,h,a)
def stroke(c,h,a,b,w,d=0,alpha=1):
 x,y=a;u,v=b;dx,dy=u-x,v-y;r=hypot(dx,dy)+1e-8
 ax,ay=-dy/r*w*.5,dx/r*w*.5
 poly(c,h,[(x+ax,y+ay),(u+ax*d,v+ay*d),(u-ax*d,v-ay*d),(x-ax,y-ay)],alpha)
def wave(c,pts,top,bottom):
 return pts+[(pts[-1][0],bottom),(pts[0][0],bottom)]
def surface(w=1920,h=1080):
 f=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h);c=cairo.Context(f)
 c.scale(w/1600,h/900);c.set_line_join(cairo.LINE_JOIN_ROUND);c.set_line_cap(cairo.LINE_CAP_ROUND)
 return f,c
ATLAS=cairo.ImageSurface.create_from_png(str(BASE/'木刻原件.png'))
CLIPS=[[(0,0),(640,0),(640,625),(0,625)],[(661,0),(1254,0),(1254,650),(661,650)],
 [(0,626),(544,626),(544,1075),(517,1091),(517,1254),(0,1254)],
 [(548,735),(1254,735),(1254,1180),(530,1180),(530,1087),(545,1076)]]
# Direct atlas sampling under a clip path. Registration points stay in original texture coordinates.
def print_at(c,part,x,y,u,v,s,a=0,op=1):
 with at(c,x,y,s,a):
  c.translate(-u,-v);path(c,CLIPS[part]);c.close_path();c.clip()
  c.set_source_surface(ATLAS);c.get_source().set_filter(cairo.FILTER_GOOD);c.paint_with_alpha(op)
def streamer(c,x,y,span,width,t,h=R,phase=0,droop=0,edge=Y):
 # Wind travels out from the point of attachment, past the two frayed tails.
 up=[];down=[]
 for j in range(29):
  u=j/28;xx=x-span*u
  yy=y+width*(u**.68)*(.45*sin(8*u-t*6+phase)+.28*sin(13*u-t*7.3+phase))+droop*u
  up.append((xx,yy));down.append((xx,yy+width*(1-.28*u)))
 poly(c,h,up+[vec(up[-7],down[-7],.52)]+down[::-1])
 line(c,edge,width*.043,up[:-2],.72)
 line(c,D,width*.066,down[:-2],.32)
 for i in (4,15,19,23):
  stroke(c,D,up[i],down[i-2],.12*width,0,.27)
def flecks(c,t,n=70,kind=0,seed=20):
 g=random.Random(seed)
 for j in range(n):
  z=.18+g.random()**2
  x=(g.uniform(-100,1700)-z*(194*t+47*cos(3*t+j)))%1850-120
  y=(g.uniform(0,940)+z*((-154 if kind==0 else 111)*t+36*sin(t*4+j)))%1050-60
  r=z*(g.uniform(2,6) if kind==0 else g.uniform(4,10))
  with at(c,x,y,r,2*t+17*j):
   poly(c,g.choice((W,Y,'fd7534')) if kind==0 else g.choice((W,Y,'e3b968','a63421')),[(0,-.4),(1,-.15),(.35,.22),(-1,.35)],g.uniform(.35,1))
def birds(c,t,x,y,s,n=12,col=K,dr=1):
 for j in range(n):
  u=j-(n-1)*.5
  px=x+dr*(abs(u)*-53+24*sin(73*j+t*.6)+22*cos(j*35))
  py=y+u*25+14*sin(j*57+t*1.7)+8*cos(j*17)
  p=t*(6.9+.42*sin(2*j))+j*1.7;h=13*sin(p)
  with at(c,px,py,dr*s*(.92+.26*cos(j*24)),.14*sin(j*6.2+t),s*(.92+.26*cos(j*24))):
   poly(c,col,[(-17,h-3),(-9,h-4,-4,h*.36-4,0,-1),(5,.35*h-4,11,h-2,18,h+2),(6,h,6,0,0,3),(-6,-1,-9,h,-17,h-3)])
   stroke(c,col,(-5,1),(8,1),2.2)
def clouds(c,t,track,base,size,col,op=1,seed=1):
 # Engraved scroll clouds travel with different wind at each height.
 rng=random.Random(seed)
 for i in range(7):
  z=rng.uniform(.48,1.2)*size
  x=(i*403+track*z+t*34*z)%2870-580
  y=base+size*rng.uniform(-125,114)
  with at(c,x,y,z):
   poly(c,col,[(-312,4),(-269,2,-75,-1,-56,-6),(-54,-24,-39,-38,-9,-30),(7,-90,124,-85,118,-31),(133,-51,194,-45,207,-6),(338,0),(209,6),(-48,7)],op)
   for k in range(3):stroke(c,col,(22+k*50,12+7*k),(-274+76*k,11+7*k),4,0,op)
   for k in range(3):
    r=38-7*k
    line(c,Y,1.45,[(60-r,-29),(60-r,-29-r*1.3,60+r*1.46,-29-r*1.3,60+r,-30),(60+r*.8,-15,50,-15,54,-28)],op*.6)
