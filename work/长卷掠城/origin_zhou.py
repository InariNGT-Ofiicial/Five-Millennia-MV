"""A sheltered inlet, unfurled farmland and the last night beyond the lattice."""
from origin_city import stars
from origin_dawn import *

def shoal(c,t,u,v):
 sky(c,'6d8a83','ffe5ad','ecd795')
 # Ripples in the fog show where the shallows are.
 for i in range(3):
  y=313+i*99
  for j in range(37):
   x=(j*67+i*106-79*(u+v)*(i+1))%2026-133
   h=59+61*abs(sin(33*j+61*i))
   col=('aca980','7c8b6c','4f7061')[i]
   oval(c,col,x,y-23,42+28*sin(9*j),h*.49)
   stroke(c,col,(x-5,y-23),(x+7,y+81),4+i,1)
   if i>0:stroke(c,col,(x+2,y+50),(x+47,y),3)
  box(c,'e3c994',0,y+39,1600,111)
  for j in range(14):
   x=(j*141-54*u)%1840-121
   stroke(c,W,(x,y+49),(x+69,y+47),2)
  box(c,'e9cd97',0,-11,1600,601,.16)
 for i in range(32):
  x=(i*91-236*v)%1974-134
  y=538+14*sin(41*i)
  for j in range(6):
   h=74+57*sin(i*24+56*j)
   dx=7*j+23*sin(t*3+j)
   stroke(c,'425a42',(x+7*j,y),(x+dx,y-h),3.6)
   stroke(c,'855737',(x+dx,y-h),(x+dx+14,y-h-37),6)
 # Hanging willow, curled scimitars of leaves on lowered branches.
 with at(c,1540-98*u,-17,1):
  line(c,'232e27',46,[(361,417),(-28,-21,-88,134,-246,51),(-386,-13,-517,34,-594,-26)])
  for i in range(25):
   x=67-i*26;y=47+38*sin(.18*i)
   h=164+109*sin(i*125)
   sway=34*cos(3*t+i*.2)
   line(c,'414f34',2,[(x,y),(x+22,y+h*.31,x+sway,y+h*.68,x+1.43*sway,y+h)])
   for j in range(9):
    xx=x+sway*j*.14;yy=y+j*h/9
    stroke(c,'465b3d' if j%2 else '5f6f48',(xx,yy),(xx+34*cos(i+j),yy+72),12)
def sandbars(c,t,u,v):
 for i in (0,1):
  x=1201-218*u-179*v-865*i;y=667+119*i
  oval(c,'d1a961',x,y,398,18)
  oval(c,'626f43',x-10,y-9,375,11)
  for j in range(61):
   xx=x+351*cos(j*86.13)
   h=32+19*sin(i+j)
   stroke(c,'736432',(xx,y-11),(xx-23+16*cos(3*t+j),y-h),4)
  if not i:
   for j in (0,1,2):
    with at(c,x+139+j*70,y-15,.8+.16*sin(j*77)):
     stroke(c,K,(-2,0),(-7,-52),3,1)
     stroke(c,K,(7,0),(5,-52),3,1)
     oval(c,'ffefd0',-5,-56,27,12)
     poly(c,K,[(-35,-56),(12,-55),(-39,-67)])
     line(c,W,6,[(13,-57),(45,-77,-5,-99,26,-101)])
     oval(c,W,26,-101,8,5)
     stroke(c,'905338',(30,-101),(74,-94+8*sin(6*t+j)),4)
def reeds(c,t,u):
 sky(c,'323f35','dda24a','c1682b')
 # Stacks of grain and field hands, silhouetted on the dike.
 for j in range(57):
  x=(j*173-103*u)%1878-85
  y=328+38*sin(j*86)
  stroke(c,'4d4929',(x,401),(x,y),5,1)
  stroke(c,'5a4e2e',(x,y),(x+41,y-29),8)
  poly(c,'51502f',[(x-51,402),(x,y-39),(x+51,402)])
 for i in range(6):
  for j in range(8):
   x=264*i+121-307*u+18*j;dx=43*sin(t*2.27+i*61+j*.24)
   stroke(c,Y,(x,430),(x+dx,253),3,1)
   for k in range(6):
    stroke(c,H,(x+dx,264-k*9),(x+dx+13*cos(k*7),241-k*8),9)
  walker(c,i*309+124,408,.59,t*.84+i,i)
 birds(c,t,1291-324*u,121,1.41,12,D,-1)

def chamber(c,t,u,isnight):
 # Behind the silhouette, lanterns can be seen through a gauze screen.
 sky(c,*(['112631','446867','562724'] if isnight else ['481622','da8540','793222']))
 for i in range(31):
  x=21+i*53-51*u
  box(c,'260f18',x,-34,6,971,.51)
  if i%7==0:box(c,'251b1f',x-14,-8,33,961)
 for j in range(10):
  x=(j*223+74*u)%1850-128
  y=83+251*abs(sin(j*85))
  halo(c,x,y,159,'ff9a33',.41)
  stroke(c,K,(x,-12),(x,y),2.1,1)
  oval(c,'b9331b',x,y,38,56)
  oval(c,H,x,y,27,49)
  for i in range(4):box(c,BR,x-34,y-30+i*21,68,4)
  stroke(c,R,(x,y+44),(x+5*sin(t*3+j),y+116),7)
 for i in range(45):
  x=(i*141+167*u)%1821-91
  y=456+166*sin(i*76)
  oval(c,'fbbc55' if i%2 else 'f2ce8b',x,y,11,7,.58)
 box(c,'cd7c59' if not isnight else '181720',0,0,1600,924,.31)
 for i in range(15):
  x=i*128-128*u
  box(c,D,x,613,28,317)
  oval(c,Y,x+15,596,22,28)
 for i in range(3):box(c,INK,-22,608+i*18,1661,12)
 # Embroidered curtain drawn back as she listens.
 for j in range(12):
  p=[(-17+23*j,918),(-38+13*j,307,69+24*j,218,568+37*j-201*u,-40)]
  line(c,'691827' if j%3 else '8e221b',34,p)
  line(c,Y,1.6,p)
 for i in range(13):ornament(c,111+18*sin(.39*i+t),112+i*63,.49,t,1)
 for i in range(24):
  q=(i*.83+.31*t)%1
  with at(c,(144*i+q*278)%1612,914*q,1,t*3+i):
   oval(c,'e99464',0,0,19,5)
def distant(c,t,u,v):
 sky(c,'050f29','163742','583e42')
 stars(c,t,314)
 for j in range(5):
  y=257+79*j
  p=[(x,y+54*sin(.006*x+j)-68*cos(j*7+.003*x)) for x in range(-6,1654,47)]
  col=('224353','1f383f','14333a','10272f','0d1c29')[j]
  poly(c,col,p+[(1667,948),(-43,948)])
  line(c,'4d7777',2,p)
  for i in range(65):
   x=(77*i-53*u-23*v)%1645
   yy=y+54*sin(.006*x+j)-68*cos(j*7+.003*x)+38+26*cos(i*8)
   stroke(c,'ffcf5e',(x,yy),(x+6+j,yy+1),4,1,.51+.4*sin(i*47+4*t))
  if j==3:break
 for i in range(13):
  x=974+i*44-52*v
  y=389+29*sin(87*i)
  box(c,INK,x,y,59,172)
  for j in range(4):box(c,H,x+13*j,y+5,7,8)
  poly(c,K,[(x-13,y),(x+19,y-20),(x+68,y)])
  if i%4==1:
   box(c,INK,x+9,y-38,39,54)
   poly(c,K,[(x-6,y-36),(x+24,y-58),(x+61,y-36)])
   for j in range(3):box(c,H,x+13+j*11,y-29,6,11)
