"""The track crosses the camp, runs under eaves, changes to a low approach on the wall."""
from ink import *
from refrain import glint
from writing import letters
def arc_track(c,t,u):
 # The last yurt roof, seen from overhead, matches the chipped golden ellipse at the next cut.
 k=S(u,6.39,7.64)
 with at(c,2153-1332*k,-622+1076*k,.46+5.68*k*k,.47*(1-k),.46+5.22*k*k-4.24*k**5):
  oval(c,'503420',0,9,273,267)
  oval(c,'ece1aa',0,0,268)
  for j in range(38):
   with at(c,0,0,1,TAU*j/38):
    poly(c,'bb6f31' if j%3 else 'd5ac59',[(0,-49),(-3,-268),(7,-268)])
    line(c,'8a5523',2,[(15,-268),(11,-245),(-16,-222)])
  oval(c,'a16832',0,0,114);oval(c,'eeba61',0,0,103);oval(c,'152933',0,0,97)
  if k<.92:
   for j in range(-2,3):
    stroke(c,'633b27',(31*j,-92),(31*j,92),8,1,1-S(k,.57,.92))
def corridor(c,u):
 # Paired column rows, directly projected. The nearest columns leave through the lens.
 v=S(u,.17,2.31);a=S(u,1.14,2.13);z0=.26+5.48*v
 vx=893-119*v;vy=386+187*a;tx=-.43+.43*a+.068*sin(3*u)
 def pp(x,y,z):return (vx+940*(x-tx)/z,vy+940*y/z)
 for j in range(15,0,-1):
  d=j*1.62-z0
  if d<.25:continue
  for s in (-1,1):
   if d>9:continue
   a1,a2=pp(s*2.37,.78,d)
   z=940/d
   if a1<-257 or a1>1857:continue
   with at(c,a1,a2,z):
    box(c,'2b1619',-.173,-5,.347,5)
    box(c,'75251b',-.133,-5,.21,5)
    box(c,'f9ad54',-.139,-5,.025,4.84)
    box(c,'271921',-.237,-.32,.474,.35)
    for j1 in range(3):box(c,'b97a46',-.218,-.31+j1*.073,.437,.023)
    box(c,'402125',-.4,-2.57,.8,.22)
    if j%2:
     with at(c,-.47*s,-1.72,1,.121*sin(3*u)):
      line(c,'1c181b',.032,[(0,-2.39),(0,-.22)])
      oval(c,'c43a1c',0,0,.214,.277)
      oval(c,'fa8639',0,0,.141,.267)
      for h in (-1,1):
       line(c,'71331a',.018,[(h*.043,-.26),(h*.15,-.21,h*.13,.18,h*.04,.257)])
       box(c,'3c2321',-.108,h*.241,.216,.062)
      for k in range(-3,4):stroke(c,'b82118',(k*.019,.286),(k*.03+.033,.47),.022)
def approach(c,u):
 h=S(u,-.08,1.53)
 cam=15*h+u*1.923
 ey=1+1.14*(1-h)+.23*cos(u*7)
 vx=1110-336*h;vy=376+198*h
 def P(x,y,d):
  z=max(.12,d-cam)
  return (vx+698*(x-.33+.71*cos(3*u))/z,vy+697*(ey-y)/z)
 for j in range(22,0,-1):
  z=j*1.6
  if z<cam-.03:continue
  for s in (-1,1):
   def slab(xa,xb,ya,yb,za,zb,co):
    poly(c,co,[P(s*xa,ya,za),P(s*xb,ya,za),P(s*xb,yb,zb),P(s*xa,yb,zb)])
   for k in range(3):
    slab(k*.76,(k+1)*.76,0,0,z-.01,z+1.61,'596a6c' if (j+k)%2 else '535d61')
    line(c,'9aab9e',2,[P(s*k*.76,0,z),P(s*(k+1)*.76,0,z)],.69)
   slab(2.21,2.92,.9,.9,z,z+1.62,'c4d5c4')
   slab(2.21,2.21,0,.9,z,z,'122631')
   poly(c,'1a3035',[P(s*2.21,-.07,z),P(s*2.21,1,z),P(s*2.21,1,z+1.62),P(s*2.21,0,z+1.62)])
   slab(2.18,2.90,.9,1.73,z,z,'11222c')
   slab(2.18,2.90,1.73,1.73,z,z+.86,'d4dcba')
   poly(c,'35494b',[P(s*2.18,.9,z),P(s*2.18,1.73,z),P(s*2.18,1.73,z+.86),P(s*2.18,.9,z+.86)])
   line(c,'efc685',3,[P(s*2.18,1.73,z),P(s*2.18,1.73,z+.86)])
def staff(c,t):
 # Messenger carrying a closed imperial dispatch, the lacquered end catches sunlight.
 stroke(c,'9e5b33',(180,12),(196,-178),31,1)
 stroke(c,'ffd085',(172,12),(188,-178),5,1)
 for j in (-155,-134,-21):line(c,'361e20',8,[(178,j),(211,j+1)])
 oval(c,'8e291e',196,-178,19,10)
 oval(c,'f4ac51',196,-180,10,5)
def cliffs(c,t,u):
 # Two nearby cypresses carve through the view at different speeds as the camera swings left.
 for k in range(2):
  x=2150+748*k-(1210+321*k)*u
  if not -727<x<2277:continue
  with at(c,x,900,1.07+.53*k,.08):
   poly(c,'0b171b',[(-91,59),(-64,-810),(-119,-1333),(58,-1370),(24,-624),(119,-200),(151,66)])
   line(c,'924029',9,[(-73,-73),(-26,-447),(-56,-972)])
   for j in range(7):
    sign=(-1)**j; y=-511-j*103
    line(c,D,36,[(0,y),(321*sign,y-156),(546*sign,y-194)])
    for i in range(9):
     xx=(302+i*41)*sign
     poly(c,'1f2928',[(xx-142,y-161),(xx-16,y-229-57*cos(i*81)),(xx+109,y-219),(xx+127,y-159)])
def turn(c,u,t):
 # The coin shot is set up by a real oblique traversal of the Go grid.
 tilt=.13*cos(2*u)
 v=S(u,.04,1.62); w=S(u,2.2,3.1)
 tx=-4.7+4.69*v;tz=-12.4+3.09*v
 theta=.63*(1-v)-.197*w
 den=3.45-.25*v
 def project(i,j,h=0):
  x=i-tx;z=j-tz
  q=max(2.0,z*cos(theta)-x*sin(theta)+den)
  return (800+1038*(x*cos(theta)+z*sin(theta))/q,87+(4.01-h+1.1*v)*743/q+84*w)
 return project
