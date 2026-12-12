"""Spoken beats. Flags, wind, birds and the writing stroke pass the eye to the next shot."""
from ink import *
from mountains import *
from palace import refugees,tower,hall
def mother(c,n):
 t=n/30;u=(n-92)/94
 v=S(u,.1,.69);pull=S(u,.83,1);track=255*u+240*v
 sky(c,'102d43','a3b7a4','eed297')
 x=1012-76*u
 sun(c,x,316,230+71*v,True,u*.19)
 clouds(c,t,-track-185,148,1.3,'d5cfaa',.39)
 horizon(c,t,track,581,2,167)
 water(c,t,x,550,950)
 skiff(c,t,1458-215*u,581,193,True)
 for j in range(2):skiff(c,t,986-325*u+380*j,619+j*35,270-60*j,False)
 ridge(c,track,720+14*v,sc=.65)
 refugees(c,t,720+14*v,.71-.14*v,232-455*u)
 # The travellers pass below the line of her gaze as the camera reaches her.
 birds(c,2*t,1262-372*u,240-137*u,1.34,9, D,-1)
 birds(c,t,1211+193*u,238-27*v,.67,5)
 rushes(c,t,-track*1.7,953,1.76)
 m=S(u,0,.34)
 s=1.51+.45*v+.16*pull
 xpos=608+65*v-626*(1-m)+90*pull
 ypos=461-70*v-41*pull
 with at(c,xpos,ypos,s,-.057+.057*v):
  # Her printed edges remain hidden below the lower gate at every scale.
  streamer(c,-210,-97,384,18,t,R,0,29)
  streamer(c,-206,-90,313,6,t,A,2,48)
  print_at(c,0,0,0,412,251,1)
 if n>135:
  vv=S(n,135,163)
  for i in range(4):
   g=i*10
   a=605+126*v-28*pull;b=513-53*v-15*pull
   line(c,'f3d79e',2.6-.39*i,[(a+47,b+g),(a+318*vv,b+22+g,a+351*vv,206+g+22*sin(t*3.2+i*.3),a+744*vv,322+g*1.6)],vv*.45*(1-S(n,153,174)))
 flecks(c,t,78,1,118)
def redcut(c,n,frame=92):
 u=lin(n,frame-6,frame+7)
 if 0<u<1:
  dx=L(-1733,3400,u)
  with at(c,dx,401,1,-.28):
   for j in range(6):
    pts=[]
    for i in range(20):
     y=-1200+124*i
     pts.append((531-j*107+112*sin(.0047*y+u*3)+31*sin(i*3.56),y))
    poly(c,[Y,R,'a52b1f','c43927','7a211c',K][j],pts+[(pts[-1][0]-1267,1400),(-1484,-1302)])
    line(c,Y,3.3,pts,.5)
def bristle(c,t,pts,w,col=K,seed=0):
 # Pressure and the separate hairs give dry, split stroke endings.
 if t<=0:return
 pts=np.array(pts,float)
 def get(u):
  v=(1-u)
  return v**3*pts[0]+3*u*v**2*pts[1]+3*u*u*v*pts[2]+u**3*pts[3]
 left=[];right=[]
 for j in range(37):
  u=t*j/36;x,y=get(u)
  dx,dy=get(u+.001)-get(u)
  off=.5*w*(.36+.54*sin(pi*(u+.123))+.45*bell(u-.84,.13)+.052*sin(163*u))/hypot(dx,dy)
  left.append((x-dy*off,y+dx*off));right.append((x+dy*off,y-dx*off))
 poly(c,col,left+right[::-1])
 rng=random.Random(seed)
 for i in range(21):
  a=rng.choice([-1,1]);v=.5+a*rng.uniform(.44,.63)
  z=rng.randint(0,19)
  line(c,col,rng.uniform(.5,2.3),[vec(p,q,v) for p,q in zip(left[z:-2],right[z:-2])],rng.uniform(.45,1))
 for i in range(24):
  j=rng.randint(2,35)
  x,y=vec(left[j],right[j],rng.choice((1.18,-.24)))
  oval(c,col,x+rng.uniform(-21,22),y+rng.uniform(-24,24),rng.uniform(.39,3.36),rng.uniform(.4,2.9),.77)
def exam(c,n):
 t=n/30;u=(n-232)/47
 sky(c,'d49c56','fff0c2','d6a462')
 sun(c,1133+111*u,342,347,True,t*.063)
 clouds(c,t,128*u,142,.91,'ffedca',.53)
 peaks(c,892,80*u,312,('879671','edcb8c','af934b'),35)
 peaks(c,968,211*u,341,('536f60','aaad67','ffcb77'),33,True)
 for j in range(-2,5):
  hall(c,593+j*307+95*u,862,.54)
  box(c,K,419+j*307+95*u,886,353,120)
 birds(c,t,264+285*u,133,.57,6)
 # Screen the distant halls with a bank of sunlit dust.
 clouds(c,t,345*u,593,1.19,'f8d89a',.54,12)
 strokes=[
 (0,5,59,[(148,92),(173,92),(219,142),(234,180)]),
 (2,7,56,[(294,54),(327,82),(338,121),(343,159)]),
 (4,10,58,[(539,41),(557,74),(478,146),(415,184)]),
 (7,14,41,[(82,257),(260,235),(438,216),(642,182)]),
 (10,18,53,[(268,233),(248,327),(92,432),(5,449)]),
 (13,20,56,[(392,227),(458,282),(598,328),(707,319)]),
 (16,23,29,[(184,392),(244,401),(380,358),(467,359)]),
 (19,28,46,[(325,309),(369,352),(338,583),(339,677)]),
 (22,31,35,[(99,528),(177,519),(371,478),(560,454)])]
 # The final long horizontal continues beyond the paper, in the direction of the tow line.
 with at(c,124-20*S(u,.8,1),46+9*u,.858+.075*u,-.054):
  for i,(a,b,w,pts) in enumerate(strokes):
   bristle(c,lin(n-232,a,b),pts,w,K,i)
  if n>=264:bristle(c,lin(n,264,278),[(95,528),(290,507),(984,398),(1829,505)],39,K,11)
  if n>266:bristle(c,lin(n,266,278),[(95,528),(290,507),(984,398),(1829,505)],9,'c8863f',61)
 # The scholar sits forward of the ink. Never run the stroke through his face.
 with at(c,1033-89*S(u,0,.47)+52*u+509*S(n,271,282),453+34*u,1.52+.19*u,-.04+.061*u):
  print_at(c,1,0,0,810,291,1)
 flecks(c,t,112,1,15)
