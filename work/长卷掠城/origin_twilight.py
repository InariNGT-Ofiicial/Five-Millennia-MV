"""Large night exteriors and a foundry hall."""
from origin_dawn import *

def vortex(c,t,u):
 sky(c,'041329','316779','b6c7aa')
 # A high spiral indicating the broken roof of the world.
 with at(c,893,212,1,0,.36+.19*u):
  for j in range(21):
   a=TAU*j/21+.9*t
   p=[]
   for i in range(48):
    q=i/47;r=146+1391*q*q
    p.append((r*cos(a+2.4*q),r*sin(a+2.4*q)))
   line(c,'255261' if j%3 else '436a75',23,p,.71)
   line(c,'93c6b8',2.7,p,.87)
   line(c,H,1.5,[(x-3,y+7) for x,y in p],.58)
 for k in (-1,1):
  for j in range(3):
   with at(c,800+527*k,570+j*72,k,-.7,1):
    pts=[(i*17-496,-203*sin(i*.083+3*t)+21*sin(i*.27+5*t)) for i in range(67)]
    line(c,D if j%2 else JADE,78,pts,.42)
    line(c,MOSS,3,pts,.76)

def night(c,t,u,v):
 # The roots of the celestial tree run out into a reflecting sky.
 sky(c,'05122b','0d4754','306b65')
 for k in (1,-1):
  with at(c,0,418,1,0,k):
   for j in range(11):
    pts=[]
    for i in range(37):
     x=54*i-97
     y=(.5+.5*cos(i*.147+u*2.1+j*.087))*306+14*j+38
     pts.append((x,y))
    if j%3==0:line(c,'39bda5',21,pts,.15)
    line(c,'88d7a1',3 if j%4 else 6,pts,.49)
   for j in range(168):
    x=(j*634+224*u)%1713-72;y=(j*431+27*cos(45*j))%481
    stroke(c,'82e6af',(x,y+18),(x+41,y+91+65*sin(j*2+t)),7,0,.12)
    oval(c,W,x,y,1+j%3,.77+j%3,.55+.39*cos(4*t+j))
 halo(c,741+137*u,384,329,'ffb758',.55)
 for j in range(12):
  a=.37*t+TAU*j/12
  r=340+204*sin(4*a+u)
  x=805+r*cos(a);y=412+185*sin(a)
  with at(c,x,y,.46+.24*sin(a),a*.32):
   glyph(c,j,1,'fae190')
 # water
 box(c,'102933',0,425,1600,526,.54)
 for i in range(187):
  x=(741*i+u*149)%1782-99;y=429+441*(i/186)**2
  stroke(c,'e7d596' if abs(x-785)<184 else '6faf9d',(x,y),(x+88*sin(i*8+2*t),y+2),3,0,.77)
def shrine(c,t,p,z):
 sky(c,'08151e','381818','dc5120')
 # Walls of the casting pit, side-lit by molten metal.
 for k in range(7):
  a=k/7
  x=210*k+132
  poly(c,'351917' if k%2 else '271719',[(x-113,-18),(x+109,-18),(x+81,361),(x+44,621),(x-78,627)])
  for j in range(4):
   pts=[(x-78+j*37,0),(x-63+j*42,376),(x-37+j*30,594)]
   line(c,BR,2.2,pts)
  line(c,'914823',3,[(x-89,-20),(x-77,608),(x+73,609),(x+87,-20)])
 halo(c,800,543,689,'ff7520',.92)
 for k in (-1,1):
  with at(c,800+k*(521+91*p),669,k,0,1):
   for i in range(3):
    d=i*155
    h=185+176*i
    box(c,K,d-112,-h,172,h+91);box(c,BR,d-96,-h+45,48,h-66)
    box(c,Y,d-108,-h+34,179,5)
    for j in range(8):stroke(c,'eb8c2c',(d-105+18*j,-h+21),(d-116+17*j,-h-32),8,1)
    flame(c,d-15,-h+19,.98+.18*cos(i*63),t,i*3)
    halo(c,d-21,-h-143,181,'ffb74d',.37)
    if i!=0:
     for j in range(4):ornament(c,d-28,-h+91+66*j,.68,t,1)
   line(c,Y,4,[(-66,-810),(-73,-333),(-164,-291)])
   stroke(c,R,(-76,-737),(-173,-254),49,.16)
