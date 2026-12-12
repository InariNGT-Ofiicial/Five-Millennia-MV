"""Specific settings for mounted travellers, the novice's bowl and the imperial seal."""
from ink import *
from mountains import sky
from writing import letters
def pasture(c,t,u):
 # Fast ground plane and a long wind-swept sky. Tiny concentric tent camps, no crags.
 sky(c,'0f3140','68a290','edd682')
 box(c,grad(0,383,0,900,'f5cf6e','759752','2d644c','0f272d'),-41,377,1700,561)
 for i in range(15):
  y=13+i*25+10*cos(37*i);x=(175*i-67*u)%2133-471
  dx=sin(i*7.26)*411
  h=52+20*cos(i*3)
  poly(c,'fff0bf',[(x-799,y+24),(x+dx*.3,y-12,x+dx-240,y+4,x+dx,y-14),(x+dx+122,y-h,x+dx+223,y-h*.66,x+dx+311,y-28),(x+dx+463,y-23),(x+444+dx,y+1),(x+915,y+6)],.099+.05*cos(i*18))
 for i in range(9):
  y=409+i*31
  pts=[(x,y+21*sin(x*.0034+36*i+u*.42)+9*sin(x*.0084+33*i+u*.19)) for x in range(-50,1715,52)]
  poly(c,['627f5d','3f725c','ecd25c','c29c42','626e40','36513a','877736','494630','675239'][i],pts+[(1701,955),(-45,955)])
  line(c,'f9d677',2.25,pts,.58)
 for i in range(24):
  x=(i*289-146*u+88*sin(i*64))%1923-127
  y=423+i%5*22-9*cos(i*4.742)
  z=.35+.20*(i%6)
  with at(c,x,y,z):
   box(c,'8d714a',-67,-43,134,43)
   box(c,'dec698',-55,-43,111,43)
   poly(c,'ffebc3',[(-81,-40),(-17,-79),(17,-79),(76,-40)])
   poly(c,'a98c60',[(0,-76),(31,-69),(74,-39),(41,-39)])
   box(c,'322121',-16,-34,33,34)
   line(c,'874327',5,[(-68,-35),(68,-35)])
   box(c,'70482e',-14,-83,29,6)
   if i%3==1:
    for j in range(3):line(c,'fdf3c2',7+2*j,[(1,-82),(3,-126,-130+12*j,-164,-156+16*sin(t),-214-15*j)],.29)
   if i%4==1:
    stroke(c,D,(77,0),(77,-169),3,1)
    streamer(c,77,-161,158,21,t,R,i,24)
 for i in range(570):
  d=(i*41.724)%1;x=(i*170.513-u*(161+813*d))%1753-76;y=514+390*d
  stroke(c,'e9bf53' if i%3 else '120f1d',(x,y),(x+17+51*d+12*cos(4*t+i),y-46*d),2+2*d,0,.71)
def courtyard(c,t,aperture):
 # Two sets of timber bays in steep one-point perspective, looking into a walled city.
 v=aperture
 box(c,grad(0,0,0,900,'551d19','e56c35','ecc372','692d26'),0,0,1600,900)
 for j in range(9):
  x=901+86*j
  y=370+40*cos(j*19)
  box(c,'944230',x,y,125,300)
  poly(c,'472427',[(x-21,y+4),(x+57,y-30),(x+129,y),(x+84,y+18),(x,y+12)])
 for i in range(48):stroke(c,'e29755',(-17,i*11),(1659,i*11+12),2,1,.19)
 for k in (-1,1):
  with at(c,800,0,k,0,1):
   for j in range(7):
    z=.13+.032*(j+1)**2
    x=(385+127*v)*z
    box(c,'311b1d',x-87*z,510-582*z,177*z,880*z)
    box(c,'682821',x-74*z,510-556*z,92*z,813*z)
    stroke(c,'fbab55',(x-66*z,501-542*z),(x-66*z,510+241*z),8*z)
    for a in (0,1,2):box(c,'ad6530',x-72*z,490+(174+22*a)*z,152*z,7*z)
    box(c,'361e20',x-125*z,501-595*z,228*z,112*z)
    for a in range(4):box(c,'ad6444',x-130*z+a*24*z,501-552*z,12*z,77*z)
   poly(c,'2e161a',[(78,385),(381,-27),(974,-14),(427,209)])
   for j in range(10):
    stroke(c,'c26e3d',(84+j*17,382-j*11),(470+89*j,-72),5,1,.9)
   if v<1:
    with at(c,652+400*v,140-50*v,1-v*.52,.054*sin(t*2)):
     line(c,Y,4,[(0,-263),(0,-44)])
     box(c,'4f2a21',-44,-97,88,34);oval(c,'e49538',0,0,66,80)
     for j in range(-3,4):line(c,'753422',1.74,[(j*11,-61),(j*23,-14,j*23,34,j*12,67)])
     box(c,'7a291e',-41,66,83,18)
     for j in range(-4,5):stroke(c,'bb341d',(6*j,82),(6*j+7,185),5)
def audience(c,t):
 box(c,grad(0,0,0,900,'151c22','743320','883116','230e11'),0,0,1600,920)
 # Backlit vermilion paper, dark silk and alternating the silhouettes of columns.
 for i in range(5):
  x=147+i*325
  box(c,'331c1a',x-111,0,254,512)
  box(c,grad(0,50,0,510,'c94920','ffb451','8e341b'),x-94,23,222,473)
  for j in range(8):
   box(c,'633324',x-85+29*j,0,6,511)
   box(c,'833c21',x-105,69*j+15,245,4)
  for j in range(4):
   for k in range(4):
    a=x-66+j*54;b=95+k*87
    line(c,'6c371e',3,[(a-23,b),(a,b-33),(a+23,b),(a,b+33),(a-23,b)])
 for k in (-1,1):
  with at(c,800,0,k,0,1):
   for j in range(7):
    x=336+j*53
    poly(c,'49161a' if j%2==0 else '7b211b',[(x-77,-12),(x-22,-19),(x+161,257,x+99,238,x+144,631),(x+4,611)])
    line(c,'ac5a2c',3,[(x-5,0),(x+74,167,x+105,405,x+108,448)])
   line(c,'edac4e',11,[(450,314),(758,391)])
   line(c,'57241c',5,[(465,333),(772,411)])
