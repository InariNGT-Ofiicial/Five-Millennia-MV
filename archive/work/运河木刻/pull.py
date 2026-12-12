"""Shadow theatre. The forward distance lives in ground space. Solve the posing against the planted ankles and rope."""
from ink import *
G='e0a958'
B='793626'
H='f1bb71'
J='ba6334'
def joint(a,b,r1,r2,d):
 x,y=a;u,v=b;dx,dy=u-x,v-y;l=hypot(dx,dy)
 if not abs(r1-r2)<l<=r1+r2:raise ArithmeticError((a,b,l))
 k=(r1*r1-r2*r2+l*l)/(2*l);q=sqrt(max(0,r1*r1-k*k))*d
 return x+(dx*k-dy*q)/l,y+(dy*k+dx*q)/l
def foot(p):
 stance=.586
 if p<=stance:return 116*(stance*.5-p),-7,0
 u=(p-stance)/(1-stance)
 x=116*(-stance*.5+S(u)*stance-(1-stance)*u*(1-u)*(1-2*u))
 return x,-7-13.5*sin(pi*u)**1.37,.73*sin(pi*u)*cos(2.5*u)
def pose(q,stress):
 p=q%1
 hip=(0,-92.5+3.35*cos(p*TAU*2-.27)+2*stress)
 legs=[]
 for u in (p,(p+.5)%1):
  x,y,a=foot(u);ankle=(x,y)
  legs.append((hip,joint(hip,ankle,50,50,-1),ankle,a))
 shoulder=(52+6*stress+1.5*sin(q*TAU),hip[1]-47+7*stress)
 return shoulder,hip,legs
def seg(c,a,b,r,s,h,light=None):
 dx=b[0]-a[0];dy=b[1]-a[1];w=hypot(dx,dy)
 with at(c,a[0],a[1],1,atan2(dy,dx)):
  poly(c,h,[(0,-r),(.44*w,-r*1.23,.75*w,-s,w,-s),(w,s),(.71*w,s*.86,.43*w,r*1.1,0,r),(-r*1.3,r,-r*1.3,-r,0,-r)])
  oval(c,h,w,0,s,s)
  if light:
   poly(c,light,[(0,-r+1),(.49*w,-r-1,.46*w,-s-1,w,-s+.3),(.64*w,-.47*s),(.48*w,-.75*r)])
   stroke(c,light,(w*.12,-r*.65),(w*.74,-.3*s),1.4)
   stroke(c,K,(w*.28,r*.59),(w*.75,0),r*.47,0,.58)
def leg(c,data,far):
 hip,knee,ankle,a=data
 h=K if far else '18383a';v='294544' if far else '528072'
 seg(c,hip,knee,16,11,h,v);seg(c,knee,ankle,10,5,'101d21',v)
 fillcloth='634128' if far else 'ad6c3b'
 for n in range(4):
  x,y=vec(knee,ankle,.5+.123*n)
  with at(c,x,y,1,atan2(knee[0]-ankle[0],ankle[1]-knee[1])):
   poly(c,fillcloth,[(-7,-3),(7,-4),(6,-1),(-7,1)])
 with at(c,*ankle,1,a):
  poly(c,K,[(-6,-4),(6,-4),(10,1,16,0,20,3),(21,5),(16,7),(-7,7)])
  stroke(c,G,(20,5),(-6,6),1.7)
  stroke(c,fillcloth,(10,0),(19,3),3)
def body(c,shoulder,hip,t,variant):
 x,y=shoulder;h=hip[1]
 shade=['1e4646','292d2a','2e4842','383a2e'][variant%4]
 poly(c,K,[(-18,h-12),(-51,h-3),(-29,h-33,-14,h-15,10,h-38),(x-22,y-8),(x-8,y-23,x+16,y-24,x+19,y-2),(x+13,y+22),(x-10,y+28,29,h-5,21,h+5),(33,h+19),(-7,h+10),(-27,h+21)])
 poly(c,shade,[(-10,h-8),(-39,h-7),(4,h-16,0,h-49,x-9,y-18),(x+10,y-19),(x+12,y+9),(25,h-18),(17,h),(-22,h+13)])
 poly(c,G,[(-18,h-18),(18,h-64,35,y-23,x+8,y-19),(x-12,y-12),(21,h-32),(x-18,y-4)])
 stroke(c,'8d9b70',(x-12,y-14),(-7,h-19),6)
 for n in range(8):
  stroke(c,'102022',(x-3,y-12+3*n),(2,h-16+n*2),3.3-.2*n)
 poly(c,'6a2d20',[(-14,h-17),(25,h+2),(22,h+10),(-14,h-7)])
 stroke(c,G,(-14,h-17),(25,h+3),2)
 for i in range(19):
  u=i*.043
  stroke(c,'92a371',(x-21+u*18,y-9+u*12),(x-41+10*u,h-23+u*7),.17+(i%4)*.069,0,.83)
 for i in range(16):
  stroke(c,K,(x-6+i*.21,y+3+i*.54),(7+i*.66,h-9+i*.3),.38,0,.88)
 for i in range(5):
  stroke(c,'d87a36',(-10,h-16+i*1.3),(19-i*2,h+2+i*.94),.47)
 streamer(c,-10,h-12,48,5,t,R,variant,9)
def head(c,shoulder,q,stress,hero):
 x,y=shoulder
 # Root of the neck sits inside the collar. Nod under the load, without deforming the print.
 with at(c,x+6,y-11,1,.17+.27*stress+.038*cos(q*TAU*2)):
  if hero:
   streamer(c,-9,-32,54,5.3,q,R,1,-4)
   streamer(c,-8,-32,70,3.2,q,A,3,3)
   print_at(c,2,0,0,151,1134,.0965)
  else:
   poly(c,J,[(0,-5),(17,-20),(30,-12),(18,-3),(11,9)])
   profile=[(12,-32),(31,-29),(32,-21),(37,-15),(33,-14),(32,-6),(27,-5),(16,-7),(9,-11),(9,-29)]
   poly(c,'bf7542',profile)
   line(c,K,.92,profile)
   poly(c,H,[(31,-26),(32,-20),(36,-15),(32,-15),(28,-20),(18,-15)])
   poly(c,'7a3724',[(15,-13),(27,-15),(31,-10),(29,-5),(19,-7)])
   stroke(c,K,(32,-12),(26,-11),.8)
   poly(c,K,[(9,-6),(-3,-19,3,-42,27,-38),(36,-35),(31,-24),(20,-25),(18,-19),(13,-21)])
   oval(c,K,7,-36,7,5)
   stroke(c,K,(32,-10),(20,-7),4)
   stroke(c,K,(33,-22),(26,-23),2.1)
   stroke(c,J,(23,-18),(11,-3),4)
   poly(c,R,[(-1,-27),(32,-31),(35,-27),(1,-21)])
   streamer(c,0,-25,34,4,q,R,1,4)
def rope(c,controls,width=5.3):
 # Catenary approximation between the successive contacts.
 for (x,y),(a,b) in zip(controls,controls[1:]):
  dx=a-x;dy=b-y;sag=min(6,.00011*dx**2)
  def pt(u):return x+u*dx,y+u*dy+sag*4*u*(1-u)
  line(c,'1e120f',width+1.4,[pt(j/9) for j in range(10)])
  line(c,'a65728',width,[pt(j/9) for j in range(10)])
  line(c,Y,width*.48,[(u,v-width*.22) for u,v in (pt(j/9) for j in range(10))])
  for j in range(max(1,int(dx/(width*.86)))):
   k=j*(width*.86)/dx;u,v=pt(k)
   stroke(c,'462717',(u,v+width*.45),(u+width*.54,v-width*.42),width*.39,.34)
def arm(c,shoulder,hand):
 j=joint(shoulder,hand,37,32,1)
 seg(c,shoulder,j,10.3,8,K,'547a67');seg(c,j,hand,7.9,4.6,B,H)
 x,y=shoulder;u,v=j
 stroke(c,H,(x,y-8),(u-3,v-8),2.4)
 line(c,J,2.3,[(u-8,v-3),(u-6,v+3),(u+4,v+6)])
 stroke(c,H,(u+2,v-4),(hand[0]+2,hand[1]+6),2.1)
 for i in range(12):
  stroke(c,'dba15b',(u-7+i*.91,v-3+i%4),(hand[0]-5+i*.8,hand[1]+3+i%6),.38,.02,.78)
  stroke(c,'98a178',(x+1,y-7+i*.57),(u-i*.53,v-9+.31*i),.36,.1,.55)
 for i in range(7):
  stroke(c,'6c301a',(u-5.3,v-2+i),(u+3,v-1+i),.27)
 x,y=hand
 poly(c,'401911',[(x-9,y+3),(x-6,y-6),(x+4,y-7),(x+8,y-2),(x+5,y+7),(x-2,y+7)])
 for i in range(4):
  xx=x+4.6-3*i;yy=y-5+abs(i-1)*.55
  seg(c,(xx,yy),(xx+.2,yy+5.6),1.56,1.68,J,H)
 stroke(c,H,(x-6,y+2),(x,y-4),4)
def procession(c,t,leader,base,scale,stress,main=True):
 travel=t/.98
 with at(c,leader,base,scale):
  cast=[];knots=[(-1370,-99)]
  for j in range(6,-1,-1):
   px=-j*176
   q=travel-j*.285+.135
   shoulder,hip,legs=pose(q,stress)
   x,y=shoulder
   palm=(x+38,y-8+2*sin(q*TAU))
   with at(c,px,0):
    leg(c,legs[0],True);leg(c,legs[1],False)
    body(c,shoulder,hip,t,j)
    head(c,shoulder,q,stress,j==0 and main)
   knots += [(px+x-6,y-13),(px+palm[0],palm[1])]
   cast.append((px,shoulder,palm,q,legs))
  rope(c,knots)
  for px,shoulder,palm,q,legs in cast:
   with at(c,px,0):
    arm(c,shoulder,palm)
    x,y=shoulder
    line(c,G,1.5,[(x-15,y-8),(x-2,y-16),(x+6,y-14)])
    for footno,(_,__,(u,v),___) in enumerate(legs):
     phase=(q+footno*.5)%1
     if phase<.26:
      for k in range(10):
       dt=phase/.26
       oval(c,Y,u-8-dt*(16+2*k),-dt*(1-dt)*(17+10*(k%4)),.9+sin(k)*.57,.8,.76*(1-dt))
def audit():
 drift=0.;err=0.
 for p in np.linspace(0,1,241):
  for w in (0,.45,1):
   a,b,legs=pose(float(p),w)
   for i,(hip,knee,ankle,_) in enumerate(legs):
    err=max(err,abs(math.dist(knee,hip)-50),abs(math.dist(knee,ankle)-50))
    cycle=(p+i*.5)%1
    if cycle<.586:drift=max(drift,abs(ankle[0]+116*cycle-116*.293))
   fin=(a[0]+38,a[1]-8+2*sin(p*TAU))
   j=joint(a,fin,37,32,1)
   err=max(err,abs(math.dist(a,j)-37),abs(math.dist(j,fin)-32))
 print('Stance drift',drift,'bone error',err)
 assert drift<1e-6 and err<1e-6
if __name__=='__main__':
 audit()
 f,c=surface(1400,788);box(c,'e2b464',0,0,1600,900)
 procession(c,.77,1007,854,3.9,.4)
 f.write_to_png(str(TMP/'pose.png'))
