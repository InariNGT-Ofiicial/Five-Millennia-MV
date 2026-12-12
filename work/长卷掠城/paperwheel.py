"""A single pin carries the five blades, the folded bud and the whole flower."""
from capital_city import bloom,halo
from ink import *

def pivot(t):
 closer=S(t,150.53,152.23)
 x=2374-1888*S(t,149.38,151.06)+118*closer
 y=550-140*closer
 z=1.7+.68*closer
 a=.11*sin(t*3)
 px=x+z*(194+133*sin(a));py=y+z*(92-133*cos(a))
 push=S(t,152.14,153.37)
 pull=S(t,153.38,154.96)
 zoom=1+3.04*push-3.36*pull
 base=788+25*sin(t*1.83)
 cx=L(px,L(797,base,pull),push)
 cy=L(py,449-53*pull,push)
 tilt=-a*push+.085*sin(pi*push)
 return (x,y,z,a),(px,py),(cx,cy),zoom,tilt

def stalk(c,t,x,y):
 # From the brass nail down to the end of the handle, in the handle's basis.
 pose,_,__,zoom,tilt=pivot(t)
 s=pose[2]*zoom;ang=pose[3]+tilt
 dz=S(t,153.22,154.84)
 col=blend(K,'456f4c',dz)
 if t<153.05:return
 if t<153.21:
  with at(c,x,y,s,ang):line(c,col,7,[(0,-19),(-5,192)])
  return
 h=961-y
 ctl=[(x,y),(x-113,y+117),(x+94,y+h*.6),(x-48,970)]
 end=(x-5*s,y+192*s)
 pts=[vec(vec((x,y),end,j/3),pt,dz) for j,pt in enumerate(ctl)]
 def curve(u):
  a,b,d,e=pts
  n,p,q=vec(a,b,u),vec(b,d,u),vec(d,e,u)
  return vec(vec(n,p,u),vec(p,q,u),u)
 stroke_width=L(7*s,16,dz)
 trace=[pts[0],sum(pts[1:],())]
 line(c,col,stroke_width,trace)
 with at(c,.22*stroke_width,0):
  line(c,'d5c470',.17*stroke_width,trace,dz)
 for i in range(4):
  leaf=S(t,153.67+.121*i,154.46+.134*i)
  if leaf<.02:continue
  k=1-2*(i%2)
  xx,yy=curve(.29+.157*i)
  with at(c,xx,yy,k*leaf,.14*sin(5*i+t)-k*(1-leaf)*.79,leaf**1.31):
   poly(c,'375b45',[(0,0),(32,-36),(28,-65),(67,-49),(96,-91),(108,-79),(132,-104),(168,-96),(216,-127),(185,-61),(154,-54),(158,-28),(87,-13),(56,1)])
   poly(c,'497b53',[(0,0),(32,-36),(28,-65),(67,-49),(96,-91),(108,-79),(132,-104),(168,-96),(216,-127)])
   stroke(c,'e3be71',(0,0),(208,-120),4)
   for j in range(1,6):
    for sign in (-1,1):stroke(c,'92a467',(31*j,-18*j),(22+30*j,-19*j+sign*23),2.1)
def spin(t):
 # Decelerate to an integer number of blade pitches, leaving one point upright.
 _,_,__,___,tilt=pivot(t)
 if t<153.37:return .11*sin(3*t)+tilt+5*t
 goal=612*TAU/5
 u=1-lin(t,153.37,153.37+2*(goal-153.37*5)/5)
 return goal-(goal-153.37*5)*u*u
def turn(c,t,x,y):
 # Blade creases split apart. Each corner folds down the same golden centre line.
 z=pivot(t)[3]*2.38*.74
 phase=spin(t)-612*TAU/5
 curl=S(t,153.38,154.63)
 split=S(t,153.39,153.96)
 join=S(t,154.21,154.91)
 r=L(z*92,112,curl)
 for j in range(5):
  dest=(j-2)*.26+.09*sin(2*t)
  pitch=L((j-2)*TAU/5+phase,dest,curl)
  length=r*(1-.14*abs(j-2)*curl)
  for side in (1,-1,0):
   if side and split<.005:continue
   grow=(split*.93 if side else 1)*(1-join**2)
   if not grow:continue
   with at(c,x,y,length/92*grow,pitch+side*split*L(.37,.088,curl)):
    a=vec((-27,-58),(-15,-41),curl);b=vec((23,-92),(0,-92),curl);d=vec((22,-29),(11,-37),curl)
    left=vec(a,(-10,-78),curl);right=vec(d,(13,-66),curl)
    dot=vec((12,-80),(-1,-88),curl)
    poly(c,blend('ffb633','ffe779',split),[(0,0),a,(*left,*b,*b),(*right,*d,*d)])
    poly(c,blend(R if not side else 'dc6118','ee9216',curl),[(0,0),a,(*left,*dot,*dot)])
    line(c,W,.63,[(0,0),a,(*left,*b,*b)],.85)
    stroke(c,'ffd87e',(0,0),dot,1.33,.2,.92)
    stroke(c,'922a11',(0,0),d,1.5,.72,.88)
 # A pearl-headed nail becomes the centre of the first spiral of stamens.
 h=L(8*z,27,curl)
 oval(c,'b14415',x,y,h*1.24)
 oval(c,'ffc140',x,y,h*1.03)
 oval(c,'fff2b3',x,y,h*(.89-.69*split))
 for j in range(41):
  u=S(t,153.45+.009*j,154.25+.006*j)
  if u<=0:continue
  az=j*2.4+phase
  d=h*.16*sqrt(j)*u
  oval(c,W if j%3==0 else 'f99113',x+d*sin(az),y+d*cos(az),h*.152*u)
def handoff(c,t,child,ground):
 pose,origin,target,zoom,tilt=pivot(t)
 x,y,z,_=pose;cx,cy=target
 if t<153.21:
  with at(c,cx,cy,zoom,tilt):
   c.translate(-origin[0],-origin[1])
   child(c,t,x,y,z,.19-.45*S(t,150.9,152.7))
 # Each blade uncovers the scorched street behind it as it turns.
 if t>=153.05:
  part=S(t,153.05,153.65)
  with at(c):
   if part<1:
    for j in range(5):
     az=spin(t)+j*TAU/5-pi*.5
     c.move_to(cx,cy);c.arc(cx,cy,1920,az-part*TAU/5,az+.001);c.close_path()
    c.clip()
   ground(c,t)
 halo(c,cx,cy,305+227*bell(t-153.47,.68),'e58017',.48*S(t,152.35,153.64))
 stalk(c,t,cx,cy)
 if t<154.91:turn(c,t,cx,cy)
 u=S(t,154.02,154.91)
 if u>.01:bloom(c,cx,cy,198*u,.22,t,.086*sin(t*2))
