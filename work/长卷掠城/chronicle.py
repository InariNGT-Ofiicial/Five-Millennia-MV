from ink import *
from writing import *
from atlas import waterway,geo,SUI,JIANGDU,GOLD,base,glowingline,nimbus
from bronze import gate,roll
from refrain import glint
from swift import swift

# The final bend of the Han canal is above Jiangdu. Aim down the tangent
# to recover the bank and the width of the original high camera at frame 186.
LOCK=655
PX,PY=GOLD[LOCK]
TX,TY=GOLD[LOCK+1]-GOLD[LOCK-1]
ROLL=atan2(TX,TY)-.65

def into_river(c,n):
 u=lin(n,177,186)
 pan=S(n,177,184.6)
 x=L(PX,795,pan);y=L(PY,444,pan)
 mag=exp(2.146*u**1.50)
 angle=ROLL*pan-.054*bell(n-183,1.87)
 # The light at the end of the route is already moving out of view as
 # the camera swings up the waterway and the place names disappear.
 fade=1-S(n,177,181)
 with at(c,x,y,mag,angle):
  c.translate(-PX,-PY)
  base(c)
  glowingline(c,GOLD,8)
  if fade>0:
   from atlas import legend
   if n<179:
    c.push_group();legend(c,205,True);c.pop_group_to_source();c.paint_with_alpha(.18)
   xx,yy=geo(*JIANGDU)
   nimbus(c,xx,yy,117,.85*fade,True)
   glint(c,xx,yy,93*fade)
 # Three frames of camera pre-roll. The far fields resolve first and
 # the channel stays gold while the actual 3D canal takes its place.
 if n>=183:
  c.push_group();swift(c,n);c.pop_group_to_source()
  front=cairo.RadialGradient(795,444,0,795,444,917)
  for k in (0,.45,1):
   front.add_color_stop_rgba(k,1,1,1,S(n+1.1*k,182.75,186))
  c.mask(front)

def map_scene(c,n):
 if n>177:
  into_river(c,n)
 else:
  x,y=geo(*SUI)
  a=1-S(n,150,156)
  mag=1+1.56*a+.017*sin(pi*lin(n,156,177))
  xx=L(x,803,a);yy=L(y,682,a)
  clock=L(175,205,lin(n,151,172))
  with at(c,xx,yy,mag):
   c.translate(-x,-y)
   waterway(c,clock,read_at=181+(n-156))
  if n<153:
   box(c,'030f17',0,0,1600,900,.79*(1-S(n,146,153)))
  if n<151:
   u=lin(n,145,151)
   # Match the centre, width and velocity of the tear on her cheek.
   with at(c,xx,441+208*u*u,.447+.15*sin(pi*u)-.29*u**3):
    poly(c,'67a190',[(0,-91),(-13,-48,-58,-13,-47,17),(-36,69,28,83,45,16),(58,-17,9,-52,0,-91)])
    poly(c,grad(0,-85,0,59,'f4b555','fff0a5','ea982c'),[(0,-112),(-9,-55,-49,-7,-39,17),(-36,55,35,67,40,12),(45,-14,13,-48,0,-112)])
    glint(c,6,9,60)
  if 151<=n<167:
   for j in range(5):
    g=lin(n,150.75+j*.92,167)
    if g<=0:continue
    with at(c,xx,yy,1,0,.83):
     c.arc(0,0,12+1120*g**1.4,0,TAU);tint(c,Y,.86*(1-g)**2);c.set_line_width(2.5);c.stroke()
   glint(c,xx,yy,18+151*bell(n-151,1.74))
  if n>=172:
   glint(c,*geo(*JIANGDU),104*bell(n-177,1.9))
 op=S(n,149,154)*(1-S(n,179,182))
 if op>0:
  inscription(c,'隋','大业元年','',165,368,op)
  letters(c,'605年',160,632,37,'ffe2ac',1,space=.66,edge=3,op=op)

def caption_jin(c,n):
 if n<65:gate(c,n)
 if 50<n<130:
  q=S(n,51,59)*(1-S(n,117,130))
  inscription(c,'永嘉','南渡','',1353,164,q)
