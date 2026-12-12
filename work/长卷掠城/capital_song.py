"""Three voices: still silk, a fractured crossing and galloping through a reed marsh."""
from ink import *
from capital_city import halo
from mountains import pine,skiff

@lru_cache(1)
def screen():
 f=cairo.ImageSurface(cairo.FORMAT_ARGB32,2050,1250)
 c=cairo.Context(f);c.scale(1.25,1.25)
 box(c,grad(0,0,0,800,'281512','773e29','271813'),0,0,1640,1000)
 for k in (0,1):
  with at(c,4+1243*k,0):
   box(c,grad(0,0,384,540,'ac744c','eecc87','ba864c'),0,0,412,654)
   for j in range(12):
    box(c,'593227',34*j,0,6,653)
    box(c,'382820',0,56*j,408,5)
    for i in range(12):
     x=34*j;y=56*i
     line(c,'653022',4,[(x,y+28),(x+17,y),(x+34,y+28),(x+17,y+56),(x,y+28)])
     box(c,'653022',x+11,y+16,12,23)
   box(c,'4b2921',335-309*k,0,56,686)
   box(c,'d79954',350-318*k,0,4,685)
 box(c,grad(0,66,0,631,'a87b51','e0c48d','c6b383'),391,47,875,587)
 # A panorama painted across six hinged silks.
 for i in range(4):
  col=['a59a71','75816b','375553','223e3c'][i]
  pts=[]
  for j in range(227):
   x=393+j*3.82
   y=326+47*i-(163-17*i)*(.44+.43*sin(x*.017+7*i)+.2*cos(j*.176+i)+.083*sin(43*j))
   pts.append((x,y))
  poly(c,col,pts+[(1256,436+26*i),(393,464+25*i)],.78)
  for j,(x,y) in enumerate(pts[::3]):
   h=36+47*sin(j*49)
   stroke(c,'294443',(x,y+6),(x-8,h*.39+y+51),2.4,.12,.36)
   if j%3==0:pine(c,x,y+4,.4+.18*sin(j*18),col)
 for k in range(3):
  y=237+k*66
  stroke(c,'f5dfa5',(415,y),(979+126*k,y+5),17,.3,.34)
 for n in range(7):
  x=620+57*n
  y=148-38*sin(n*.51)
  line(c,'483e2d',3,[(x-18,y-8),(x,y),(x+17,y-7)])
 for i in range(7):
  xx=386+i*146
  box(c,'613a26',xx,24,13,635)
  box(c,'d1a260',xx+8,24,3,635)
  for y in (62,494):
   box(c,'965328',xx-6,y,24,37);box(c,Y,xx-2,y+9,14,3)
 for i in (0,1):
  y=24+i*542
  box(c,'2a1a18',374,y,916,33);box(c,'b68447',376,y+4,911,3)
 return f

def interior(c,t):
 u=S(t,178.49,184.5)
 with at(c,-18-67*u,-26-35*u,.801+.073*u):
  c.set_source_surface(screen());c.paint()
 for k in (-1,1):
  x=806+583*k+14*cos(t*.91)
  halo(c,x,437,298,'f4a23b',.44)
  box(c,'34231a',x-56,459,112,169)
  poly(c,'b17a42',[(x-84,615),(x-24,523),(x-53,440),(x+53,440),(x+24,523),(x+84,615)])
  box(c,'7b2818',x-12,309,24,133)
  stroke(c,Y,(x-7,309),(x-7,440),4)
  halo(c,x,284,103,'ffbd38',.64)
  oval(c,'f8a222',x,282,12,27)
  stroke(c,W,(x,305),(x+13*sin(t*7.6),239+19*cos(t*8)),17)
  # Low curtains come into view as the camera passes the outer columns.
  for i in range(6):
   a=5+i*12
   x0=800+k*(773-21*i+85*u)
   poly(c,('4d1b1a','761f18','952f1b')[i%3],[(800+k*(194+a),-16),(x0,108+10*i),(x0+73*k,608),(x0+137*k,608),(x0+31*k,92+7*i)])
   line(c,'edac67',2,[(800+k*(224+a),-10),(x0+3*k,111+i*10),(x0+79*k,611)])

def branch(c,x,y,s,snow=True):
 with at(c,x,y,s):
  for j in range(9):
   xi=9*sin(44*j);yi=-24*j
   dx=121*sin(j*62)-40;dy=-86-45*cos(j*6.35)
   line(c,'253940',7,[(0,yi),(xi+dx*.39,yi+dy*.38),(xi+dx,yi+dy)])
   if snow:stroke(c,'e0e7d9',(0,yi-3),(xi+dx,yi+dy-4),3)
   for i in range(4):
    u=.45+.17*i
    line(c,'264248',2.2,[(xi+dx*u,yi+dy*u),(xi+dx*u+34*cos(j),yi+dy*u-31),(xi+dx*u+46*cos(i-j),yi+dy*u-64)])
  poly(c,'233a42',[(-19,0),(-14,-89),(-9,-180),(8,-252),(6,-163),(14,-114),(16,0)])
  stroke(c,'758f8b',(-11,-31),(-7,-174),8)

def bridge(c,t,p):
 # A broken stone span, no landmark implied. The white strand is the snow line.
 box(c,grad(0,-38,0,846,'203c4d','829fa4','d3e3cf'),-32,-24,1679,984)
 for j in range(7):
  x=(j*407-65*t)%2108-211
  y=128+118*cos(j*43)
  stroke(c,'cddaca',(x,y),(x+642,y+8),46,0,.14)
 for k in range(3):
  q=.12+.37*k
  for j in range(13):
   x=j*165+53*cos(j*36)-p*194*q-55
   y=367+34*k
   h=151-31*k+51*sin(j*37)
   col=('476676','385462','2f4853')[k]
   box(c,col,x-87,y-h,171,h)
   poly(c,col,[(x-124,y-h+11),(x-72,y-h-31),(x+42,y-h-59),(x+112,y-h+1)])
   line(c,'c5d6ce',5,[(x-114,y-h+2),(x-71,y-h-31),(x+43,y-h-58),(x+107,y-h)])
   for i in range(4):
    if (j+k*11)%5:
     box(c,'253e4c',x+i*32-72,y-h+22,13,24)
    else:
     box(c,'ff9851',x+i*32-72,y-h+22,12,24)
     stroke(c,'d57342',(x+i*32-72,y-h),(x+i*32-71,y-h-96+23*cos(i*7+t*7)),18)
  box(c,'bdcfd0',0,166+103*k,1620,245,.13)
 box(c,grad(0,415,0,700,'94aeb0','2d4c5b','1e373d'),0,414,1600,285)
 for k in range(2):
  with at(c,732+250*k-66*p,264+46*k,1 if k else -1,0,1):
   poly(c,'233942',[(0,0),(583,73),(1119,113),(1106,345),(821,311),(734,138,503,101,464,318),(337,332),(356,260,208,70,-13,102),(9,79),(-47,58),(-6,45),(-43,9)])
   for j in range(24):
    x=46*j
    stroke(c,'728889',(x,.12*x+73),(x+23,.12*x+11),3,1,.73)
    if j>3:
     y=49*j*.12
     line(c,'243940',12,[(x,y+2),(x,y-87)])
     oval(c,'d6e2d8',x,y-84,8)
   line(c,'aebbb5',2,[(12,80),(363,122),(1061,177)])
   line(c,'1e3945',13,[(125,-56),(422,-22),(1092,61)])
   line(c,'deeae1',6,[(125,-64),(422,-27),(1092,54)])
   line(c,'dbe8e0',14,[(-37,5),(321,43),(1082,126)])
   line(c,'304954',13,[(-22,-57),(0,-5),(92,11)])
   for h in (0,51,109):
    line(c,'152934',9,[(0,27+h*.31),(-86-h,135),(-118-h,167+h)])
  for i in range(76):
   xx=(i*73+19*t+22*k)%1750-50;y=475+99*k+62*cos(i*73)
   stroke(c,'c4d3ce',(xx,y),(xx+121*cos(i*6),y+2),3,.1,.72)
 poly(c,'abbfba',[(-10,587),(315,606),(622,623),(915,585),(1430,637),(1610,603),(1620,951),(-20,952)])
 for j in range(168):
  x=(j*211.7-293*p)%1710-77;y=620+274*((j*18.13)%1)
  stroke(c,'dce1cf' if j%3 else '6b8990',(x,y),(x+171*sin(j*71),y-3),4.5,.53,.68)
 branch(c,261-368*p,728,1.94)
 branch(c,1746-337*p,644,1.29)
 branch(c,1629-272*p,699,1.85)

def reeds(c,t,x,y,r,col,hot):
 with at(c,x,y,r):
  for i in range(7):
   dx=48*cos(i*8)-57+17*sin(3.2*t+i)
   h=127+42*cos(i*5)
   x0=i*13
   line(c,col,3.7,[(x0,0),(x0, -54,x0+dx*.73,-h*.71,x0+dx,-h)])
   stroke(c,hot,(x0+dx,-h),(x0+dx*1.4,-h-47),11,.39)
   poly(c,col,[(x0,-9),(x0-7,-91,x0-41,-72,x0-88,-126),(x0-56,-93,x0-11,-84,x0,-9)])

def shallows(c,t):
 q=t-187.54
 box(c,grad(0,0,0,850,'344f5b','f5dca7','93a782'),0,0,1600,921)
 for j in range(8):
  x=(j*831-42*q)%2111-493
  oval(c,'f2e8bd',x,162+54*cos(j),348,15,.29)
 for j in range(2):
  pts=[(k*33,318+43*j+21*sin(k*.4+j+q*.2)+13*sin(k*6.73+2*j)) for k in range(-1,53)]
  poly(c,'9aaa91' if j==0 else '6a8983',pts+[(1691,406),(-33,406)])
 for i in range(6):
  x=(i*381+71*cos(64*i)-103*q)%2231-369;y=361+16*cos(31*i)
  w=118+26*sin(6*i)
  poly(c,'476756',[(x-173,395),(x-96,y-7),(x+14,y-23),(x+66,y-8),(x+161,397)])
  for j in range(3):
   a=x-97+j*11
   line(c,'294738',2.9,[(a,391),(a+6,y-61+21*sin(i*33+j))])
   oval(c,'48665a',a,y-66+21*sin(i*33+j),17,44)
  if i==3:continue
  box(c,'c7b986',x-w*.53,y-52,w,81)
  poly(c,'424c41',[(x-w*.88,y-47),(x-w*.27,y-95),(x+w*.29,y-79),(x+w*.84,y-42)])
  stroke(c,'325555',(x-77,y-33),(x+77,y-38),3,.91)
  for k in range(4):box(c,'3a5556',x-27+k*21,y-35,9,28)
  stroke(c,'254742',(x-w*.63,y+12),(x+w*.65,y+13),9,.7)
 box(c,grad(0,361,0,756,'d5d9a7','6a9991','204c52'),0,389,1600,438)
 for j in range(158):
  x=(j*747-224*q)%1880-136;y=402+236*((j*14.968)%1)
  stroke(c,'e5e0af' if j%3 else '387373',(x,y),(x+178*sin(j*64),y+1),3.4,.04,.92)
 for i in range(3):skiff(c,t,((1801-463*i-96*q)%2185)-169,422+61*i,163-21*i)
 for i in range(10):reeds(c,t,(231*i-316*q)%2203-164,641,.61+.15*sin(i*49),'46614f','bb8543')
 birds(c,t,1488-131*q,186-31*cos(q*2),1.21,12,'37423d',-1)
 poly(c,'253c34',[(0,608),(221,581),(773,616),(1111,574),(1602,593),(1613,923),(0,923)])
 poly(c,'a1955e',[(0,632),(1603,622),(1600,873),(0,844)])
 for i in range(95):
  xx=(i*271-1232*q)%1890-221;yy=620+249*((i*17.393)%1)
  stroke(c,'625032' if i%2 else 'c0b978',(xx,yy),(xx+236*sin(i*749),yy-6),5,.22,.66)

def marsh_edge(c,t):
 box(c,'1b3331',-4,857,1611,75)
 for i in range(10):
  r=1.04+.53*cos(i*5)
  reeds(c,t,(257*i-1369*(t-187.54))%2409-220,949,r,'1a302e','7e6a47')
