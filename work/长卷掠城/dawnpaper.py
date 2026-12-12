"""From the train window to a child's page. Morning sunlight is reflected by glass."""
from ink import *
from mountains import water,sky,skiff
from writing import letters,stamp
from refrain import glint
@lru_cache(1)
def town():
 f=cairo.ImageSurface(cairo.FORMAT_ARGB32,3240,1120);c=cairo.Context(f)
 c.scale(1.24,1.24)
 r=random.Random(552)
 for i in range(70):
  x=r.uniform(0,2701);h=r.uniform(161,273);w=r.uniform(33,128)
  box(c,'688b85',x,690-h,w,h)
  for j in range(15):box(c,'b3b584',x+8,704-h+j*8,w*.69,2)
 # A curved, twisting ribbon tower and a trapezoidal opening on another roof.
 for x,h,w,k in [(1288,541,139,1),(1450,427,102,2),(1531,401,96,3),(487,289,121,0),(1834,374,141,0),(379,359,93,0),(2092,256,145,1),(70,450,124,3),(2320,339,117,2)]:
  with at(c,x,690):
   if k==3:
    for j in range(12):
     z=1-j*.066
     box(c,'203947',-w*z*.5,-31*j-66,w*z,68)
     box(c,'9caa8e',-w*z*.3,-31*j-66,w*z*.38,39)
     for i in range(4):stroke(c,'d79549',(-w*z*.54,-31*j-56+i*6),(w*z*.54,-31*j-56+i*6),2)
    line(c,D,4,[(0,-h+19),(0,-h-57)])
   elif k==1:
    for i in range(120):
     u=i/120;dx=31*sin(pi*u)*u;radius=.51*w*(1-.329*u)
     split=radius*cos(u*2.7+.51)
     y=-h*u
     box(c,'6daba3',dx-radius,y,radius*2,-h/120-1)
     box(c,'173949',dx-radius,y,radius+split,-h/120-1)
     box(c,'e9bc69',dx+split-3,y,7,-h/120-1)
     stroke(c,'93b6a0',(dx-radius,y),(dx+radius,y),1,1,.76)
    line(c,Y,3,[(-w*.41,-h+5),(w*.21,-h-19),(w*.4,-h+5)])
   else:
    poly(c,'355c63',[(-w*.55,0),(-w*.39,-h),(w*.39,-h),(w*.55,0)])
    poly(c,'a8ad83',[(-w*.49,0),(-w*.39,-h),(-w*.21,-h),(-w*.21,0)])
    for j in range(36):stroke(c,'92b3a0',(-.4*w,-h+j*11),(.39*w,-h+j*11),2.1,1)
    if k==2:poly(c,'efcd86',[(-33,-h+16),(33,-h+16),(21,-h+83),(-20,-h+83)])
 # Pearl tower
 with at(c,871,685):
  line(c,'193745',13,[(0,0),(0,-559)])
  stroke(c,'ad6b45',(0,-544),(0,-633),6,.44)
  for k in (-1,1):
   stroke(c,'20424d',(k*112,16),(0,-287),25,1)
   stroke(c,'ecbb6b',(k*112,16),(0,-287),5,.5)
   stroke(c,'83948a',(k*18,0),(k*9,-425),12,1)
  for y,r0 in [(-219,76),(-424,55),(-517,16)]:
   oval(c,'452228',0,y,r0+4)
   oval(c,grad(-r0,y-r0,r0,y+r0,'ffb752','c0402d','612331','172e3b'),0,y,r0)
   for j in range(-7,8):
    d=r0*j/8;xx=sqrt(r0**2-d*d)
    stroke(c,'ffc567',(-xx,y+d),(xx,y+d),1.6,1,.82)
   stroke(c,'143041',(-r0-6,y),(r0+6,y),8,1)
   for j in range(-3,4):
    s=j*.32*r0
    line(c,'ffde88',1,[(0,y-r0),(1.3*s,y-r0*.73,1.3*s,y+r0*.73,0,y+r0)])
 for j in range(40):
  x=67*j;h=86+int(63*(1+cos(12.771*j)))
  box(c,'1a3540',x,690-h,73,h)
  box(c,'3d6e75',x+4,691-h,22,h)
  for k in range(6):
   for i in range(11):box(c,'f6bf4f' if sin(i*j+6*k)>.12 else '76ac9c',x+11+k*10,704-h+12*i,6,4,.76)
 return f
def pupil(c,t,x,y,z):
 # A three-quarter face. The nearer eye and collar are outside the distant temple.
 u=t-261.87;smile=S(u,1.21,2.67)
 with at(c,x,y,z,.019*sin(t*3)):
  poly(c,'152834',[(-152,-27),(-169,-198,42,-281,121,-133),(134,-74,118,27,62,134),(-94,171)])
  for j in range(4):
   line(c,'0d1d27',14-j*2,[(-86,21),(-115,162,-199,192,-298,104+33*sin(u*4+j*.72))])
  poly(c,'ad5937',[(-82,17),(32,53),(37,169),(-72,189),(-85,98)])
  poly(c,'e39149',[(-45,89),(32,77),(29,165),(-12,166)])
  poly(c,'164365',[(-301,446),(-248,211,-215,163,-82,97),(34,132),(163,199),(222,476)])
  poly(c,'f4e7be',[(-87,99),(-179,156),(-36,368),(18,429),(146,205),(36,121),(14,167)])
  poly(c,'418193',[(-281,394),(-218,196),(-171,163),(-105,242),(-167,302)])
  line(c,'8dd1ce',6,[(-105,114),(-194,176),(-274,395)])
  line(c,'22617b',9,[(-86,111),(-4,214),(47,141)])
  with at(c,0,3,1,-.14*smile+.064*cos(1.55*u)):
   face=[(-103,-82),(-63,-171,94,-164,121,-82),(130,-54),(124,-22),(136,-8),(145,2),(133,12),(124,14),(119,50,87,83,45,93),(-6,98,-79,50,-103,15)]
   poly(c,'f6b975',face);line(c,D,3.1,face)
   poly(c,'dc7948',[(-86,-89),(-49,-96),(-34,-38),(-71,-17),(-38,45),(32,93),(-21,78),(-81,25)])
   poly(c,'ffdb92',[(-24,19),(18,-10),(77,13),(60,38),(30,46)])
   poly(c,'f89160',[(-26,19),(51,9),(36,35),(-21,34)],.74)
   oval(c,'dc8052',-80,1,26,31)
   line(c,'8a3d27',5,[(-91,-3),(-92,-17,-63,-15,-71,7)])
   poly(c,'142534',[(-82,40),(-109,-16),(-135,-157),(-27,-202),(85,-179),(119,-132),(131,-51),(92,-80),(56,-115),(75,-62),(14,-71),(-16,-103),(-21,-79),(-51,-76),(-57,-9)])
   for j in range(8):
    x=-91+24*j
    line(c,'39515b',2,[(x*.57,-168),(x,-145,x-6,-107,x+8,-83+10*cos(j*5))])
   for j in range(2):
    xx=5+96*j;yy=-17-7*j;extent=32-15*j
    stroke(c,'202531',(xx-extent,-51-4*j),(xx+extent,-56-4*j),7,.49)
    gap=(1-bell(u-.93,.092)-bell(u-3.54,.08))
    with at(c,xx,yy,extent/32,-.049,.1+.9*gap):
     poly(c,'fff3cc',[(-31,2),(-12,-24,20,-19,30,-5),(31,2),(4,12),(-24,9)])
     oval(c,'161f25',10,-4,13,16);oval(c,'805230',10,4,8,4);oval(c,W,15,-11,4)
     line(c,'131f2a',4.2,[(-33,2),(-17,-22,18,-27,31,-4)])
   line(c,'b36331',3,[(77,-2),(92,14),(84,16)])
   line(c,'953926',3.7,[(38,47-7*smile),(66,55+6*smile,78,44,90,40-2*smile)])
   stroke(c,'ffdfa6',(65,65),(77,61),3)
   for s in (-1,1):stroke(c,'ec5a2c',(-79,-117+13*s),(-42,-67+13*s),8,.83)
  streamer(c,-17,183,372,34,t,R,.38,82)
  streamer(c,-16,185,291,24,t,'dc3924',3,124)
  poly(c,'a9211c',[(-133,120),(-29,197),(-16,283),(29,211),(67,157),(39,134),(6,171),(-93,98)])
  poly(c,'ed4323',[(-88,114),(12,178),(49,129),(22,211),(-22,196)])
  stroke(c,Y,(-92,108),(4,182),3)
def rising(c,t):
 u=t-260.33
 a=S(u,0,2.45);b=S(u,1.51,3.36);near=S(u,3.67,6.11)
 sky(c,'155465','ebb366','f6d99c')
 for j in range(4):clouds(c,t,133*u+381*j,105+j*97,.83,'ffe6a3',.46,70+j)
 with at(c,-186+241*a+128*b,33+127*(1-a)+144*b,1.19-.28*a-.13*b):
  c.scale(1/1.24,1/1.24);c.set_source_surface(town(),0,0);c.paint()
 yy=33+127*(1-a)+144*b+683*(1.19-.28*a-.13*b)
 water(c,t,856,yy,963)
 for i in range(4):skiff(c,t,(551*i+u*102)%2067-128,yy+17+i*11,91,False)
 glint(c,-186+241*a+128*b+1277*(1.19-.28*a-.13*b),50+170*(1-a)+144*b+(1.19-.28*a-.13*b)*181,44+182*bell(u-1.58,.31))
 birds(c,1.1*t,u*224-110,161+32*cos(t),1.07,9,D)
 # The trackside parapet slides below the field of view as the camera turns to the girl.
 if u<3.07:
  y=613+328*S(u,.32,2.93)
  vx=2350*u
  for i in range(9):
   x=(vx+301*i)%2709-626
   stroke(c,'17373d',(x,y),(x-251,y+288),26,1)
   stroke(c,'66928b',(x,y),(x-251,y+288),3,1)
  box(c,'18313a',-2,y-6,1608,28)
  box(c,'eeb65c',-2,y-6,1608,6)
  for i in range(2):
   x=-1253-3143*i+vx
   poly(c,'14323f',[(x-317,-12),(x-183,-12),(x+108,953),(x-31,953)])
   stroke(c,'9e9a69',(x-186,-4),(x+93,918),10,1)
   stroke(c,'578583',(x-293,-4),(x-14,918),8,1)
   stroke(c,'14323f',(x-96,423),(x+362,-6),42,1)
 # Reflections and the passing window pillars reveal who has been looking out.
 for j in range(4):
  xx=(u*339+581*j)%2340-480
  poly(c,'fef2c6',[(xx,0),(xx+61,0),(xx+412,930),(xx+362,930)],.092)
 if b>0:
  with at(c,-562*(1-b),188*(1-b)):
   box(c,'0f2731',0,0,251,900)
   line(c,'193b48',98,[(190,-258),(238,529),(261,784,338,805,490,813),(2320,854)])
   line(c,'528682',7,[(249,-261),(290,515),(308,747,372,774,516,786),(2350,803)])
  pupil(c,t,422-944*(1-b)+131*near,433-39*near+5*sin(6.1*u),1.32+.52*near)
  xx=-1280+693*(u-1.47)
  poly(c,'ffdf81',[(xx,-20),(xx+126,-20),(xx+698,943),(xx+449,941)],.101)
  poly(c,'fff3d7',[(xx-20,-20),(xx,-20),(xx+494,945),(xx+462,942)],.07)
 box(c,D,0,0,1600,900,1-S(u,0,.25))
 if near>.86:
  with at(c,800,1179-1086*S(u,5.55,6.15),1,-.17):
   box(c,'172e3a',-995,-35,2130,1234);box(c,'f1c577',-984,-21,2104,1234)
   for j in range(5):box(c,'8c4930',-888,14+j*17,1995,3)
def finale(c,t):
 if t<266.48:rising(c,t)
 else:
  from pages import ending
  ending(c,t)
