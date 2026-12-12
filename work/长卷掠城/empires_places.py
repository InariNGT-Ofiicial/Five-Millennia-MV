"""Courtyard, kiln, estuary, palace and the observatory. Coordinates are stage units."""
from ink import *
from mountains import sky,water,ridge
F='ffe8ac'
def haze(c,x,y,r,col,alpha):
 g=cairo.RadialGradient(x,y,0,x,y,r)
 for u,v in ((0,1),(.47,.52),(1,0)):g.add_color_stop_rgba(u,*rgb(col),alpha*v)
 box(c,g,x-r,y-r,2*r,2*r)
def winds(c,t,base,col,tilt=0):
 for j in range(52):
  x=(127*j-t*(139+47*cos(j)))%2180-380
  y=base+211*sin(2.57*j)+36*cos(j+t*.7)
  stroke(c,col,(x+314,y),(x,y+tilt),1+j%5,0,.52)
def torn(c,t,v):
 # Wind-scoured ramparts behind the moving standards.
 sky(c,'332237','d66038','ecc771')
 winds(c,t,183,'E9BD84',-24)
 for j in range(7):
  x=j*371-114-v*119;h=270+102*sin(j*16)
  haze(c,x,h,266,'fb7923',.76)
  for i in range(4):
   a=i/3
   xx=x+17*sin(j+i+t*4)
   poly(c,'332530',[(x-37,h+54),(x-83,h-84,xx+41,h-123,xx-184,h-244),(xx-291,h-394),(x-47,h-225,x+133,h-60,x+31,h+2)],.15+.09*a)
 for z in range(2):
  fillcol=('5c3030','26232a')[z]
  y=406+137*z;dx=(v*171+157)*z
  for i in range(9):
   x=244*i-56-dx
   h=y-61*cos(18*i+z)
   box(c,fillcol,x,h,248,352)
   for k in range(7):
    box(c,fillcol,x+k*36,h-23,25,26)
   if i%2==z:
    poly(c,fillcol,[(x-1,h+86),(x+27,h-95),(x+139,h-95),(x+167,h+116)])
    stroke(c,Y,(x+23,h-92),(x+138,h-92),3,1)
    for j in range(4):box(c,'df7436',x+38+23*j,h-61,11,29)
   for j in range(6):stroke(c,'b86a40',(x,h+16+j*23),(x+242,h+14+j*23),1.6,0,.76)
 ridge(c,-773*v,639)
def inkcourt(c,t,q):
 sky(c,'29504c','d6dba2','7d8260')
 # Cool morning shafts fall through a grove in front of a colonnade.
 for i in range(7):
  x=100+i*393
  poly(c,'eff2cd',[(x,-85),(x+154,-85),(x-462,697),(x-912,697)],.23)
 for i in range(26):
  x=(i*263-32*q)%1903-131
  with at(c,x,632,.34+.74*sin(i*8)**2,.1*cos(i*7)):
   col=('306258','143b38','42674a')[i%3]
   for j in range(7):
    y=-149*j
    box(c,col,0,y-145,15,142,.69)
    stroke(c,Y,(0,y-8),(0,y-139),2.5,1,.67)
    box(c,col,-2,y,18,6)
   for k in range(3):
    y=-149*(k+2)
    line(c,col,2,[(5,y),(66,y-106,116,y-120,172,y-99)],.8)
    for j in range(4):
     xx=37*j+46;dy=y-(47+26*j)
     poly(c,col,[(xx,dy),(xx+23,dy-7),(xx+67,dy+35+21*sin(t*4+i*7+j))],.86)
 for j in range(3):
  y=532+j*54
  box(c,'42342d',-41,y,1720,9)
  for i in range(31):box(c,'56382c',i*56-9,y,11,136)
 box(c,grad(0,615,0,888,'aa753d','2d2021'),-45,622,1691,401)
 for j in range(19):
  x=(j-9)*112+800
  stroke(c,Y,(x,622),(x+(x-800)*1.13,927),2,1,.61)
 for k in (-1,1):
  for j in range(2):
   x=800+k*(491+233*j+55*sin(.4*q))
   box(c,'2a201e',x-42-j*9,-68,84+j*18,788)
   box(c,'782e21',x-29,-68,40,698)
   box(c,'ba6338',x-22,-68,8,721)
   for u in (146,160,573,591):box(c,'d3a25e',x-45,u,90,6)
   box(c,'271c1d',x-64,609,128,39)
   for m in (-1,1):
    poly(c,'432726',[(x,196),(x+m*119,38),(x,24)])
    line(c,Y,3,[(x,145),(x+m*74,47)])
 box(c,D,-8,-35,1650,107);box(c,Y,-6,66,1632,6)
 for i in range(31):
  x=54*i
  line(c,'be7339',3,[(x,18),(x+39,18),(x+39,47),(x+11,47),(x+11,34),(x+23,35)])
 for j in range(20):
  x=(77*j-179*q)%1706-42;y=(j*141+102*q)%759
  with at(c,x,y,1,q*3+j):poly(c,'796d2d',[(-18,0),(1,-6),(19,0),(4,5)])
def kiln(c,t,q):
 sky(c,'122633','743f34','d89252')
 for j in range(21):
  x=j*89-79*q
  box(c,'241f22',x,0,79,623)
  for i in range(8):stroke(c,'6c472c',(x+6+i*10,63),(x+3+i*10,586),2.1,0,.73)
 for i in (31,140,512):
  box(c,D,-40,i,1730,62)
  stroke(c,Y,(0,i+53),(1690,i+53),4,1)
 for x in (125,348,658,1260,1512):
  line(c,Y,3,[(x,46),(x,469)])
  for k in (119,205,349,382):
   oval(c,'61321f',x,k,8,16);oval(c,Y,x,k,3,8)
  poly(c,K,[(x-72,631),(x-41,399),(x-17,365),(x+19,365),(x+52,393),(x+72,631)])
  for k in range(5):line(c,'bc7743',3,[(x-38,426+k*27),(x,446+k*27),(x+37,426+k*27)])
 haze(c,896,676,662,'f56424',.91)
 for i in range(23):
  x=346+i*47;y=623+33*cos(i*43)
  poly(c,'eb5219',[(x-48,y+92),(x-29,y-101),(x+21*sin(t*7+i),y-166-64*sin(t*6+i)),(x+56,y+92)],.79)
 box(c,'1c2224',0,683,1670,257)
 for j in range(8):box(c,'b15d2a',0,701+22*j,1600,4)
def threshold(c,t,red):
 # Foreshortened facades, a clear road at the base of a city gate.
 sky(c,*[('1b393f','c0ad77','e3c772'),('5a2920','e29255','e6b852')][red])
 winds(c,t,177,'eac38b')
 for k in (-1,1):
  with at(c,800,408,k,0,1):
   col='8c4630' if red else '255051'
   poly(c,col,[(109,0),(864,-214),(864,263),(104,113)])
   for i in range(13):
    x=126+i*63;y=-x*.23
    box(c,col,x,y-36,37,61)
    stroke(c,Y,(x,y-32),(x+33,y-36),2)
    if not red:box(c,'b98d4a',x,y+31,13,97)
   for i in range(8):
    stroke(c,Y,(108,11+i*17),(823,-178+i*51),.7,1,.81)
 box(c,'3d3027',-16,594,1655,345)
 for i in range(14):
  stroke(c,'da9246',(613+26*i,571),(-201+i*145,938),2,1)
def islet(c,t,q):
 # Piles, moorings, muted reflections, a single low fishing village.
 sky(c,'345454','d4d7b8','c0bd96')
 winds(c,t,306,'dce5c2')
 for i in range(37):
  x=(i*71+51*q)%1900-150
  y=295+96*sin(3.56*i)
  line(c,'719a87',4,[(x+7,495),(x,y)])
  for j in range(4):oval(c,'819d7e',x+8*sin(27*j),y+j*24,32+7*j,38,.44)
 for i in range(12):
  x=164*i-137+94*q;y=397+47*sin(i*12)
  if i in (4,5,6):continue
  box(c,'c2b393',x,y,153,84)
  for k in range(3):box(c,'302925',x+22+k*39,y+19,19,44)
  poly(c,'243c3c',[(x-27,y),(x+35,y-66),(x+93,y-59),(x+173,y+2)])
  line(c,'e7c684',2,[(x+8,y-8),(x+39,y-64),(x+89,y-58)])
 water(c,t,1135,467,974)
 for i in range(12):
  x=137*i+41*q
  stroke(c,'355654',(x,461),(x+14,527),14,0,.54)
 poly(c,D,[(461,634),(687,615),(841,659),(748,688),(457,678)])
 for i in range(21):stroke(c,Y,(510+14*i,693),(500+14*i,588+72*sin(11*i)),2,0)
 for i in range(14):
  x=1630-37*i
  line(c,'11463c',4,[(1731,-31),(x,37,x-102,85+79*sin(i*5),x-147+32*cos(i*t),112+149*cos(i*3))])
