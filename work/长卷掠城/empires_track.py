"""廊下急行、秦阶上冲。轨迹用世界坐标，灯柱和人物过近裁面时自然出框。"""
from ink import *
from palace import hall,walker
import empires_roles as cast
import empires_places as place

def grove(c,t,q):
 h=S(q,-.08,1.62)
 flight=932*h+133*S(q,.86,3.5)-145*S(q,3.43,5.79)
 side=-137+139*h+21*sin(q*2.2)
 axis=691+112*h
 y0=314+105*h
 eye=201-81*h
 def project(x,z,e=0):
  s=981/max(32,z-flight)
  return axis+(x-side)*s,y0+(eye-e)*s,s
 def pt(x,z,e=0):return project(x,z,e)[:2]
 w=1.037+.23*h
 with at(c,800-side*.22,450,w):
  c.translate(-800,-450);place.inkcourt(c,t,q)
 clouds(c,t,q*114,296,.79,'b199ae',.32)
 # Rushing plank floor and receding shadow stripes.
 top=pt(0,2090)[1]
 box(c,grad(0,top,0,936,'bc884d','482a24','1e1d20'),-100,top,1860,990)
 for j in range(-13,14):
  stroke(c,'efb66a',pt(j*112,2100),pt(j*112,flight+64),.91,7,.57)
 for j in range(26,0,-1):
  z=j*80
  if z<flight+80:break
  stroke(c,'422523',pt(-1800,z),pt(1800,z),1236/(z-flight),1)
  if j%4==1:
   poly(c,'1d2928',[pt(-582,z),pt(610,z+213),pt(610,z+293),pt(-582,z+80)],.39)
 for j in range(12):
  x,y,s=project(-1285+219*j+q*78,1930)
  walker(c,x,y,.76*s,t*.73+j*.39,j)
 for k in (-1,1):
  x,y,s=project(k*(169-47*S(q,.68,2.14)),1511-32*k)
  with at(c,x,y,s*(1 if k<0 else 1.04)):
   cast.salutation(c,t,k==-1)
 # Cross the lintel, then the pair of outer columns.
 for j,z in enumerate((1390,990,610,290)):
  if z<flight+111:continue
  for k in (-1,1):
   x,y,s=project(k*295,z)
   if not -420<x<2050:continue
   with at(c,x,y,s):
    box(c,D,-24,-602,48,602);box(c,'822c1b',-17,-600,26,586)
    box(c,'c9813b',-11,-600,3,590)
    for a in (0,31,245,278):
     box(c,'ab6537',-28,-a-11,56,8);box(c,Y,-26,-a-9,53,2)
    line(c,Y,3,[(0,-221),(-k*104,-314)])
  a,b,s=project(0,z,306)
  box(c,D,-50,b-130*s,1700,152*s);box(c,Y,0,b+19*s,1600,2*s)
  for i in range(-7,8):
   x=a+i*43*s
   if -150<x<1800:line(c,'c5803f',1.5*s,[(x,b),(x+28*s,b),(x+28*s,b+9*s),(x+6*s,b+9*s)])
 for j in range(21):
  z=1097-49*j
  if z<flight+52:break
  dx=(-1)**j*(95+182*sin(j*4)**2)+min(0,side)*.18
  x,y,s=project(dx,z)
  if not -550<x<2130:continue
  with at(c,x,y,s,.11*cos(j*1.2)):
   oval(c,D,0,1,26,8);oval(c,'416135',0,1,19,5)
   for i in range(5):stroke(c,'172d27',(i*5-12,0),((i-2)*18,-22+8*sin(j+i)),7)
   for i in range(7):
    u=-63*i
    box(c,'0c3435',-8,u-62,16,63);box(c,'34615a',-5,u-61,4,62)
    box(c,'79905c',-9,u-2,18,2.2)
   with at(c,0,-126*(1+j%2),(-1)**j,0,1):
    line(c,D,1.8,[(0,0),(40,-42,73,-28,112,-42)])
    for i in range(6):
     a=15*i+16;b=-11-5*i
     poly(c,'133436',[(a,b),(a+19,b-4),(a+32,b+16+12*sin(t*4+i))])

def squat(c,t,flame):
 poly(c,D,[(-46,0),(-21,-18),(-13,-120),(-49,-138),(-62,-171),(60,-171),(46,-139),(15,-120),(23,-18),(44,0)])
 for j,w in [(-154,52),(-147,49),(-132,31),(-103,15),(-33,18),(-17,25)]:box(c,Y,-w,j,w*2,3)
 flame(c,0,-167,.79,t)

def climb(c,t,q,flame):
 # Each step, officer and rail is projected from the same rising stair.
 p=.84*S(q,.04,1.78)+.16*S(q,.61,2.96)
 travel=1305*p
 side=113*(1-p)-74*sin(pi*p)
 axis=786+54*(1-p)
 ground=292+146*p
 def P(x,z,e=0):
  s=938/max(42,z-travel)
  return axis+s*(x-side),ground+(145-.199*(z-travel)-e)*s,s
 def pt(*a):return P(*a)[:2]
 for k in (-1,1):
  x,y,s=P(k*685,2110,-257)
  hall(c,x,y,s*1.96)
 x,y,s=P(0,1750)
 box(c,'210f15',0,y,1600,1020)
 for j in range(50,-1,-1):
  z=j*35
  if z<travel+61:break
  poly(c,'8e542c',[pt(-318,z),pt(318,z),pt(318,z+35,-7),pt(-318,z+35,-7)])
  poly(c,'3b1d1a',[pt(-318,z),pt(-318,z,-7),pt(318,z,-7),pt(318,z)])
  stroke(c,Y,pt(-318,z),pt(318,z),1.2,1,.88)
  poly(c,'8c201c',[pt(-86,z),pt(86,z),pt(86,z+35),pt(-86,z+35)],.78)
  for k in (-1,1):
   line(c,Y,2,[pt(k*83,z),pt(k*83,z+35)])
   line(c,Y,2,[pt(k*207,z,61),pt(k*207,z+35,61)])
   if j%3:continue
   x,y,s=P(k*207,z)
   if -166<x<1766:
    box(c,'8a301f',x-9*s,y-60*s,18*s,62*s)
    stroke(c,Y,(x-6*s,y),(x-6*s,y-61*s),1.8*s,1);oval(c,Y,x,y-62*s,11*s)
   if j%6:
    x,y,s=P(k*273,z)
    if -340<x<1940:cast.witnesses(c,t,x,y,s*.84,-k,1+(j//6%2)*3,True)
   elif j%12==0:
    x,y,s=P(k*338,z)
    if -980<x<2570:
     with at(c,x,y,s*k,0,s):squat(c,t+j,flame)

def braziers(c,t,v,flame):
 for j in range(5):
  z=478+j*351-1794*v
  if z<90:continue
  s=941/z
  x=792+s*((-1)**j*302+76*cos(j))
  if -2400<x<4250:
   with at(c,x,441+s*201,s*(-1)**j,0,s):
    squat(c,t+j,flame)
