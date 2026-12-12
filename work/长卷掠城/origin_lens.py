"""The flight through the first fissure, and the banks of the river below."""
from ink import *
from mountains import sky

def fissure(c,t):
 # Broken slabs on both sides of a radial opening. The eye overtakes each face in turn.
 p=lin(t,3.08,4.21);travel=1420*p
 drift=40*sin(pi*p)-49*sin(2*pi*p);heave=153*sin(p*pi)
 for j in range(6,-1,-1):
  z=217+179*j-travel
  if z<26:continue
  w=(23+58*j+87*S(t,3.21,3.77))*S(t,3.11+j*.032,3.52+j*.031)
  for k in (-1,1):
   def P(x,h,d):
    lens=874/(z+d)
    return 800+(k*(x+w)-drift)*lens,409+(h+heave)*lens
   rim=[];rear=[]
   for i in range(19):
    h=-903+100*i
    r=(19*sin(i*39+j*71)+17*cos(i*11+j)+.08*abs(h))*S(p,0,.35)
    rim.append(P(r,h,0));rear.append(P(r+17,h,140))
   poly(c,blend('081620','52231a',j/8),rim+[P(2030,967,0),P(2030,-900,0)])
   for i in range(18):
    poly(c,('bd5429','8e3828','eb8030','753122')[(i*3+j)%4],[rim[i],rim[i+1],rear[i+1],rear[i]])
    line(c,'ffae3f',1.5,[rim[i],rear[i]])
    a,b=rim[i];s=630/z
    for z0 in range(3):
     stroke(c,'c17645',(a+k*s*(26+z0*31),b),(a+k*s*(125+z0*71),b-93*s),s*(4+3*z0))
   line(c,Y,max(1,1264/z),rim);line(c,W,max(2,2900/z),rear)

def ravine_fall(c,t,hut,flame,walker):
 # Pitch down at the start. As the river opens we bank hard to land in the settlement.
 p=lin(t,8,9.37);a=.19*p+.81*S(p,.04,.86)
 rise=1-a;f=940;roll=-.53*rise**1.4+.08*sin(a*pi*2)
 angle=1.26*rise+.035
 sa=sin(angle);ca=cos(angle)
 h=28+1008*rise**2.23
 travel=785*(.56*a+.44*p)
 eye=83*rise-18-81*S(p,.47,.90)
 def centre(z):return 49*sin(.0041*z+.23)+46*sin(.0082*z-1.17)
 def P(x,z,y=0):
  d=z-travel;dy=h-y;lens=f/max(21,ca*d+sa*dy)
  return 800+(x-eye)*lens,445+(ca*dy-sa*d)*lens
 def bank(k,z):return centre(z)+(101+9*sin(z*.018))*k
 sky(c,'803127','ffb152','ffe9a5')
 with at(c,800,445,1,roll):
  c.translate(-800,-445)
  low=max(travel-1160,travel+(15-sa*h)/ca)
  horizon=P(0,4100)[1]
  box(c,grad(0,max(0,horizon),0,1074,'f6a941','ffce65','e07017'),-1600,horizon,5000,5300)
  for n in range(225):
   z=(n*197.01-46*t)%2660-500
   if z<low:continue
   x=centre(z)+91*sin(n*73)
   stroke(c,W,P(x,z),P(x+3,z+22),4.4,.8,.94)
  for k in (-1,1):
   grid=[low+(4100-low)*(i/68)**1.37 for i in range(69)]
   base=[P(bank(k,z),z) for z in grid]
   poly(c,'ad5529',base+[(800+k*7600,horizon),(800+k*7600,8000),base[0]])
   # Layered loess escarpments stand above a narrow sand shelf.
   for j in range(8):
    upper=[];lower=[]
    for z in grid:
     x=bank(k,z)+k*(49+j*109+13*sin(j*.8+.036*z)+31*sin(j+.011*z))
     hh=13+22*j+42*(1+.79*sin(z*.012+j*.48+k))*(.14+j*.14)+4*sin(z*.047+j)
     upper.append(P(x,z,hh));lower.append(P(x-14*k,z,max(0,hh-68)))
    poly(c,blend('eeac5b' if k<0 else 'd17938','ec9a45',j/7),upper+[(800+k*15200,upper[-1][1]),(800+k*15200,6900)])
    poly(c,blend('763223' if k<0 else '99401c','58242a',j/8),upper+lower[::-1])
    line(c,'ffca70',1.6,upper)
    for i in range(0,len(grid)-1):
     if not -180<upper[i][0]<1800:continue
     poly(c,'9e5428' if i%3 else 'ca7333',[upper[i],upper[i+1],lower[i]],.78)
     stroke(c,'f6a342',upper[i],lower[i],3,.12,.72)
   # A few clusters of thatched huts sit directly at the waterline.
   edge=[P(bank(k,z)+k*31,z) for z in grid]
   poly(c,'ce8738',base+edge[::-1]);line(c,W,2.4,base);line(c,Y,2,edge)
   for i in range(35,-14,-1):
    z=85*i+k*21
    if z<low+17:continue
    x=bank(k,z)+k*(12+9*sin(i*41))
    xx,yy=P(x,z)
    if not -320<xx<1980 or yy>1350:continue
    s=940/max(61,ca*(z-travel)+sa*h)
    if i%4:
     roof=[P(x+dx,z+dz,7) for dx,dz in [(-13,-12),(13,-12),(13,12),(-13,12)]]
     poly(c,'843923',roof+[P(x-13,z+11),P(x-13,z-12)])
     tip=P(x,z,22)
     for n,b in enumerate(('412526','d78538','a34b29','532528')):
      poly(c,b,[roof[n],roof[(n+1)%4],tip]);line(c,Y,1,[roof[n],tip])
     if a>.67:
      with at(c,xx,yy,s*.091):
       hut(c,0,0,1,True)
    if (i+1)%3:
     flame(c,xx+14*s,yy,.12*s,t,i)
     for g in range(3):walker(c,xx+s*(12-6*g),yy,.036*s,t+i+g,g)
  if p<.46:
   for k in (-1,1):
    clouds(c,t,-187+k*1760*p,430+k*(43+1575*p),2.1+p,'fce6b3',.75*(1-S(p,.03,.46)),35+k)

def skim(c,t,bird,surge):
 from origin_world import storm
 p=lin(t,12.37,14.77);travel=1530*p-53*sin(2*pi*p)
 eye=-56*cos(1.6*pi*p)
 h=42+64*(1-S(p,.04,.47))+39*sin(pi*p*1.8)
 roll=.14*cos(pi*p*2.2)-.08
 def P(x,z,y=0):
  f=927/max(18,z-travel)
  return 800+f*(x-eye),480+f*(h-y)
 storm(c,t,p)
 with at(c,800,450,1,roll):
  c.translate(-800,-450)
  box(c,grad(0,481,0,974,'d5cc87','267077','102e42'),-224,477,2116,805)
  for j in range(357):
   z=2634-(j*317.5)%2500
   if z<travel+42:continue
   xx=232*sin(167*j)
   a=P(xx,z);b=P(xx+6,z+42)
   stroke(c,Y if j%6 else W,a,b,1+616/(z-travel),.14,.79)
  # Pass close to a staggered line of rock needles. Each spray plume is on its own plane.
  for i in range(12,-1,-1):
   z=223+156*i
   if z<travel+26:continue
   k=1 if i%2 else -1
   x=k*(154+39*sin(11*i))
   xx,yy=P(x,z);q=927/(z-travel)
   if -410<xx<2030:
    tall=162+84*cos(i*13)
    rim=[P(x+k*dx,z+dz,tall*w) for dx,dz,w in [(-52,19,0),(-36,-3,.41),(-28,9,.39),(-11,14,.97),(19,13,.65),(25,14,.34),(36,0,.72),(59,-4,0)]]
    poly(c,'173b46',rim);line(c,'dcd69a',max(1,q),rim[:4])
    for j in range(7):
     poly(c,'255758' if j%3 else '447b72',[P(x+k*(j*5-31),z,0),P(x+k*(j*6-12),z,tall*(.66-.04*j)),P(x+k*(j*5-21),z,0)])
    for j in range(4):
     line(c,W,2,[P(x-71,z-j*5),P(x,z-17-j*6),P(x+67,z-4-j*7)],.7)
   if i%2==0:
    xx,yy=P(61*cos(i),z)
    surge(c,t,xx,yy+.9*q,.19*q,t+i,'1b4f57')
  scale=.78+1.06*S(p,.18,.69)-.46*S(p,.73,.96)
  x=166+984*S(p,-.15,.72)-309*S(p,.73,1)
  y=248+194*S(p,.0,.47)+45*cos(p*11)-132*S(p,.79,1)
  with at(c,x,y,scale,.17*cos(p*11)):bird(c,t,1)
  for j in range(4):
   z=371+j*393
   if z<travel+33:continue
   xx,yy=P((-1 if j%2 else 1)*26,z)
   q=927/(z-travel)
   surge(c,t,xx,yy+72*q,q*.38,t+j,'0e3643')
 if t>=14.57:
  x,y=935,329;r=S(t,14.57,14.87)
  from origin_dawn import halo
  halo(c,x,y,866,W,.73*r)

def stone(c,t,bird,surge):
 from origin_dawn import arc,halo
 p=lin(t,14.76,15.71);q=lin(t,14.77,15.35)
 sky(c,'32666e','96b99a','6d9990')
 box(c,grad(0,560,0,932,'ffd98b','266068','172e38'),0,560,1600,400)
 for j in range(153):
  x=(193*j-372*t)%1900-250;y=562+(j*137)%378
  stroke(c,W,(x,y),(x+131,y),1.4+2.7*sin(17*j)**2,.17,.4)
 for j in range(3):surge(c,t,304+j*653-450*p,624,.77,t+j,'396c6a')
 with at(c,126-147*p,295-132*S(p,.14,.73),5.1,-.05):bird(c,t,1,.33,False)
 x=707+324*q;y=301+51*q+350*q*q
 if q<1:
  with at(c,x,y,1-.39*q,q*5.6):
   rim=[(-63,12),(-36,-37),(21,-43),(72,-8),(49,21),(-7,41)]
   poly(c,'5f3830',rim);line(c,Y,4,rim);poly(c,'de8845',rim[:4]);stroke(c,W,(-31,-28),(51,-13),6)
 if q>=1:
  u=lin(t,15.35,15.73)
  halo(c,x,y,389,W,.62*(1-u))
  for j in range(7):
   with at(c,x,y,1,0,.18):arc(c,0,0,18+(447-46*j)*u,0,TAU,W,6,.85*(1-u))
  for i in range(91):
   xx=x+u*493*sin(11*i)
   yy=y-(124+413*abs(cos(i*7)))*4*u*(1-u*.81)
   stroke(c,W,(x*.19+.81*xx,y*.27+.73*yy),(xx,yy),4+9*sin(11*i)**2,.26,.89)
 if t<14.94:halo(c,844,293,741,W,.55*(1-S(t,14.77,14.94)))

def doorways(c,t,hut):
 # Three passes at domestic scale. Lintels and lintel shadows overtake the ferryman.
 p=lin(t,17.26,18.52)
 if p<=0:return
 for i in range(2,-1,-1):
  d=586+251*i-1126*p
  if d<64:continue
  q=850/d
  x=774+q*(34*i-82)
  y=455+q*81
  with at(c,x,y,q):
   for k in (-1,1):
    xx=k*163
    box(c,'231f1b',xx-14,-304,28,395)
    box(c,'88502d',xx-7*k,-294,5,348)
    for n in range(5):stroke(c,Y,(xx-16,-194+n*6),(xx+12,-197+n*6),2,1)
    if k<0:continue
    line(c,K,2,[(xx-37,-194),(xx-37,-128)])
    oval(c,'ff9f39',xx-37,-126,13,23)
    for n in (-1,1):box(c,'743722',xx-49,-128+17*n,25,7)
   poly(c,K,[(-243,-281),(-193,-316),(181,-312),(263,-287),(258,-195),(-263,-196)])
   stroke(c,Y,(-258,-201),(258,-202),2,1)
   for j in range(25):stroke(c,'744527',(j*16-183,-316),(j*19-219,-204),7,1)
