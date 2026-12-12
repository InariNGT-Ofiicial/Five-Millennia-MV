"""A processional alley, the raised terrace, and the relay over the pass."""
from origin_dawn import *
from origin_city import settlement,clay

def lane(c,t):
 p=lin(t,31.29,33.17)
 zeye=1237*(.34*p+.66*S(p))
 eye=38*sin(p*6.2)
 h=31+56*(1-p)**2+46*S(t,32.42,33.23)
 tilt=352+115*sin(p*pi)-114*p
 def P(x,z,y=0):
  f=916/max(19,z-zeye)
  return 800+f*(x-eye),tilt+f*(h-y)
 settlement(c,t,1,.6*p)
 box(c,grad(0,tilt,0,1000,'d99352','96502d','361e1f'),0,tilt+22,1600,992)
 for x in range(-8,9):
  line(c,'d59759',2,[P(x*16,3200),P(x*16,zeye+18)],.72)
 for i in range(55):
  z=43*i
  if z>zeye+15:line(c,'efc885',1,[P(-141,z),P(149,z)],.64)
 for i in range(17,0,-1):
  z=i*159
  if z<zeye+64:continue
  f=916/(z-zeye)
  for k in (-1,1):
   xx=k*(152+19*sin(i))
   def pt(a,b,y):return P(xx+k*a,z+b,y)
   # The eaves are lower than the eye at the beginning and tower above it as it descends.
   wall=[pt(-49,-47,0),pt(-49,54,0),pt(-49,54,55),pt(-49,-47,55)]
   poly(c,'723523',wall);line(c,Y,f*.47,wall)
   for n in range(5):
    b=-39+17*n
    poly(c,'ffad45' if (i+n)%3 else K,[pt(-49,b,14),pt(-49,b+11,14),pt(-49,b+11,44),pt(-49,b,44)])
    line(c,'8f461e',f,[pt(-49,b,28),pt(-49,b+11,28)])
   poly(c,'542522',[pt(-49,-47,0),pt(49,-47,0),pt(49,-47,55),pt(-49,-47,55)])
   for n in range(11):line(c,'995235',f,[pt(-46+n*9,-47,0),pt(-46+n*9,-47,54)])
   crest=91+13*sin(41*i)
   roof=[pt(-62,-60,53),pt(-62,61,53),pt(0,32,crest),pt(0,-32,crest)]
   poly(c,'4a231b',roof);line(c,Y,.68*f,roof)
   poly(c,'ba672b',[pt(-62,-60,53),pt(62,-60,53),pt(0,-32,crest)])
   for n in range(15):
    line(c,'b47536',f,[pt(-62,-60+8*n,53),pt(0,-32+4*n,crest)])
    line(c,'764629',.9*f,[pt(-59+8*n,-60,53),pt(0,-32,crest)])
   line(c,Y,f,[pt(-66,-60,53),pt(64,-60,53)])
   if i%2==1:
    x,y=pt(-72,-31,8)
    flame(c,x,y,.21*f,t,i)
    halo(c,x,y-24*f,52*f,'ff9025',.38)
    poly(c,K,[pt(-79,-30,0),pt(-64,-30,0),pt(-60,-30,10),pt(-83,-30,10)])
   for n in range(2):
    x,y=P(k*(67-27*n+9*cos(i+n*42)),z-34+n*31,0)
    if -163<x<1743 and y<1266:
     with at(c,x,y,-k*f*.19,0,f*.19):walker(c,0,0,1,t+i*.37+n,i+n)
 birds(c,t,1504-1157*p,154-61*p,1.42,9,K,-1)

def staircase(c,t):
 p=lin(t,35.94,37.46)
 zeye=-358+690*(.33*p+.67*S(p));eye=-37+94*p
 def P(x,z,h):
  f=838/max(21,z-zeye)
  return 800+(x-eye)*f,545+f*(72+43*p-h)
 if zeye<0:
  poly(c,'421e1c',[P(-173,0,0),P(173,0,0),P(173,zeye+8,0),P(-173,zeye+8,0)])
  for i in range(-8,9):line(c,'a4542a',2,[P(i*19,0,0),P(i*19,zeye+8,0)])
  for i in range(1,11):
   if -i*32>zeye:line(c,'261c20',4,[P(-173,-i*32,0),P(173,-i*32,0)])
 f=838/(702-zeye)
 x,y=P(0,702,112)
 with at(c,x,y,f*.77):
  hall(c,0,0,1,True)
  for j in range(-5,6):
   flame(c,j*49,8,(.22+.44*p+.15*cos(21*j))*S(t,35.94,36.46),t,j)
 for j in range(21,-1,-1):
  z=32*j;h=5*j
  if z+32<zeye+22:continue
  a=P(-173,z,h);b=P(173,z,h)
  poly(c,'51221e',[a,b,P(173,z+32,h),P(-173,z+32,h)])
  poly(c,'251c1d',[a,b,P(173,z,h-6),P(-173,z,h-6)])
  line(c,'e98841',1.4,[a,b])
  for k in (-1,1):
   x=k*158
   p0=P(x,z,h);p1=P(x,z,h+41)
   line(c,'5e251f',6,[p1,P(x,z+32,h+46)])
   if j%3==0:
    f=838/max(29,z-zeye)
    line(c,D,11*f,[p0,p1]);oval(c,Y,*p1,6*f)
    if j%2==0:
     flame(c,*p1,.52*f,t,j)
     halo(c,p1[0],p1[1]-49*f,86*f,'ffa225',.38)

def fly(c,t,watch):
 from origin_zhou import distant
 p=lin(t,48.25,51.38);u=S(t,48.25,49.83);v=S(t,49.81,51.38)
 travel=1375*p+981*u
 eye=15+53*sin(p*5.3)
 h=136+78*cos(p*5.2)+84*v
 horizon=309+99*sin(p*5.66)
 def P(x,z,y=0):
  f=1004/max(19,z-travel)
  return 800+(x-eye)*f,horizon+f*(h-y)
 distant(c,t,u,v)
 with at(c,800,447,1,.085*sin(pi*3*p)):
  c.translate(-800,-447)
  for j in range(15,-1,-1):
   z=419+j*342
   if z<travel+68:continue
   k=(-1)**j
   x=146*k+36*sin(71*j)+51*sin(j*.71)
   hill=42*cos(j*6.9)
   f=1004/(z-travel)
   foot=P(x,z,hill)
   ridge=[P(x+dx,z+dz,hill+dh) for dx,dz,dh in [(-512,45,-283),(-160,23,-91),(-93,19,-26),(-68,0,0),(69,0,-1),(137,17,-61),(175,33,-42),(413,15,-208)]]
   col=blend('091828','224950',min(1,(z-travel)/4409))
   poly(c,col,ridge+[(ridge[-1][0],1483),(ridge[0][0],1483)])
   line(c,'a67549',1.9,ridge)
   for i in range(27):
    xx=x+(i-14)*18
    y=hill-41-max(0,abs(i-13)-5)*17
    line(c,'274548',min(6,f*3),[P(xx,z,y),P(xx+88,z-9,y-111)])
    a,b=P(xx,z,y-13*sin(41*i));stroke(c,Y,(a,b),(a+6*f,b),max(1.6,2*f),.82,.7)
   intensity=S(t,48.19+j*.188,48.39+j*.188)
   watch(c,*foot,f*.59,t,j,intensity)
   if intensity>.001:halo(c,foot[0],foot[1]-128*f,132*f,'ff6c2d',.48*intensity)
 cinders(c,t,128)
 inscription(c,'西周','烽火','',227,156,S(t,48.25,48.64)*(1-S(t,50.68,51.21)))
