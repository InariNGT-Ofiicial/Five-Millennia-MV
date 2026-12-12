"""Wind-sculpted clay, shadow theatre, and a celestial chart."""
from ink import *
from mountains import sky,ridge
from empires_places import haze,winds,F
def yardang(c,t,q):
 sky(c,'496e78','f2bf79','c7692b')
 for k in range(8):
  x=(413*k-151*t)%2166-291
  y=105+k*24+55*sin(k*6)
  poly(c,'f9cf8a',[(x,y),(x+147,y-27),(x+711,y-39),(x+951,y-52),(x+379,y+3)],.39)
 for row in range(2):
  for j in range(9):
   xx=(431*j-q*(148+row*391)-313+row*197)%3003-662
   h=(.52+.37*sin(j*46+0.2*row))*(.68+row*.45)
   with at(c,xx,465+row*104,h):
    p=[(-478,-4),(-231,-61),(-137,-137),(-124,-194),(-98,-231),(-69,-392),(28,-403),(43,-361),(109,-336),(118,-273),(162,-247),(184,-129),(318,-14)]
    dark=['a05f3a','863d28'][row];lit=['d58f53','d66d30'][row]
    poly(c,dark,p)
    poly(c,lit,[(-473,-4),(-235,-59),(-132,-143),(-99,-236),(-67,-394),(31,-405),(19,-327),(-11,-306),(4,-210),(-59,-171),(-9,-71),(118,-28)])
    line(c,'ffe096',4,p[:7])
    for z in range(17):
     u=z/17;y=-374+349*u
     x=15-67*u
     stroke(c,'efad65',(x-71-79*u,y),(x+109+103*u,y-26),5+6*sin(7*z)**2,0,.72)
    for z in range(9):
     stroke(c,'692f23',(78+9*z,-324+22*z),(79+12*z,-71),5+.5*z,0,.53)
 # Wind carries fine sand off the ridge.
 for j in range(85):
  x=(421*j-976*t)%2476-249;y=291+261*abs(sin(16*j))+34*cos(t*4+j)
  stroke(c,F,(x,y),(x+321+95*sin(j*54),y-11),3+4*sin(j*.5),0,.45)
def lattice(c,t,p):
 for k in (-1,1):
  ox=811+k*(516+141*p)
  with at(c,ox,0,k,0,1):
   box(c,'412022',-222,0,675,815)
   box(c,'8e5938',-166,0,594,779)
   for j in range(14):
    box(c,'5e3028',-154+j*44,0,13,796)
   for j in range(6):
    box(c,D,-212,66+j*112,878,11)
  for j in range(8):
   x=ox+79*j*k
   stroke(c,'bd8d52',(x,0),(x,751),4,1)
def theatre(c,t,v):
 # A gold shadow-puppet screen against a dark proscenium.
 sky(c,'110b18','612b21','922718')
 box(c,grad(304,118,516,732,'d69c5e','ffe89a','f1b755'),201,126,1213,599)
 for j in range(23):
  x=256+j*52
  stroke(c,'c26b32',(x,146),(x+16,662),1.7,1,.39)
 for y in (87,708):
  box(c,'3b2123',121,y,1370,48)
  for j in range(34):
   x=j*42+91
   line(c,'c39753',3,[(x,y+9),(x+32,y+9),(x+32,y+38),(x+5,y+38),(x+5,y+22),(x+25,y+22)])
 for j in range(8):
  x=216+j*171
  line(c,D,2,[(x-24+9*sin(t*2),83),(x,571),(x+18,771)])
 for k in (-1,1):
  with at(c,800,0,k,0,1):
   for j in range(6):
    x=434+j*74
    path0=[(x-227,-16),(x+201,-8),(x+104,478),(x+97,808),(x-58,808),(x-13,523,x-129,34,x-227,-16)]
    poly(c,['841c1c','5e211e','9d211a','521e1f'][j%4],path0)
    line(c,Y,2.7,path0)
   for j in range(11):
    line(c,Y,2,[(88+31*j,-12),(478,-132,613,231,671,593)],.4)
   for j in range(10):
    x=457+j*30
    box(c,'741e1a',x,382+27*cos(.31*j),37,497)
    stroke(c,'e28439',(x+3,419),(x+7,831),2.7)
 ridge(c,0,714)
def heaven(c,t,q):
 # Constellation, ecliptic and gnomon. The rings are engraved guides, not discs.
 sky(c,'071223','12303d','64352b')
 haze(c,639,316,822,'285e61',.61)
 for k in range(4):
  y=501+k*16
  pts=[(j*37,y+23*sin(j*.53+k+q*.39)+12*cos(.17*j+q)) for j in range(-1,51)]
  poly(c,['20303c','142732','152333','101824'][k],pts+[(1834,923),(-43,912)])
  line(c,'416175',2,pts)
 for i in range(164):
  x=(i*103.713+89)%1606;y=(i*52.571)%529
  r=.91+1.93*sin(47*i)**2
  oval(c,F if i%3 else W,x,y,r,a=.56+.31*cos(t*3+i))
 with at(c,793,738,1,.047*q):
  for r in (510,594,608,667,786,799,861,1035):
   c.arc(0,0,r,pi,TAU);tint(c,'e8b35b',.52);c.set_line_width(1.6);c.stroke()
  for i in range(147):
   with at(c,0,0,1,i*pi/146-pi/2):
    stroke(c,Y,(0,-795),(0,-762 if i%5 else -718),3 if i%5==0 else 1.5,0,.8)
    if i%7==0:stroke(c,Y,(0,-482),(0,-1112),1.3,1,.44)
 groups=[[(61,315),(128,218),(213,213),(221,142),(310,104),(399,151)],[(646,118),(712,98),(757,119),(812,97),(887,105),(892,155),(836,166),(812,97)],[(1021,175),(1155,125),(1189,87),(1236,131),(1293,113),(1391,209),(1466,206)]]
 for j,group in enumerate(groups):
  with at(c,43*sin(q*.77+j),29*cos(q*.86+j)):
   line(c,'95b6a8',2.4,group,.87)
   for i,(x,y) in enumerate(group):
    r=7+1.6*cos(i+t*3)
    haze(c,x,y,25,Y,.55);oval(c,W,x,y,r)
    stroke(c,F,(x,y-19),(x,y+20),2.4,1)
    stroke(c,F,(x-16,y),(x+16,y),2.4,1)
 for j in range(3):
  u=lin(q,3.29+j*.21,4.81+j*.21)
  if 0<u<1:
   x=1445-1076*u;y=-36+936*u
   stroke(c,Y,(x,y),(x+464*u,y-404*u),6,0)
   haze(c,x,y,67,Y,.53);oval(c,W,x,y,7)
