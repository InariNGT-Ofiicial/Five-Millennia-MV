"""Ancient environments, built separately for each place and camera."""
from mountains import sky
from ink import *

def heavens(c,t,q):
 # Charred rock plates peel away from a slit of molten quartz.
 for j in range(11):
  a=j/11
  y=566+341*a
  p=[(x,y-110*cos(x*.008+j*.5)*a-56*sin(x*.021+j*.81)) for x in range(-64,1702,83)]
  poly(c,blend('f4792c','20131a',a),p+[(1720,1047),(-90,1051)])
  line(c,Y,2.4,p,.7)
  for k in range(5):
   x=(k*632-306*j)%1615
   stroke(c,W,(x,y-16),(x+67*cos(j),y+141),4)
 for j in range(40):
  l=(t*1.5+j*.34)%1;x=j*367%1480
  stroke(c,W,(x,732-l*480),(x+26*sin(54*j),802-l*480),2.4,0,l)
 
def prayer(c,t,u):
 # Long ribbons of ochre mist in an unfathomable star field, with layers of floating land.
 sky(c,'082039','388888','f1cc76')
 for j in range(15):
  pts=[]
  for i in range(41):
   x=-100+47*i
   y=204-249*sin(.0021*x-.7)-.18*x+228+j*12+56*sin(i*.17+j*.31+1.5*t)
   pts.append((x,y))
  line(c,W if j%3==1 else '88dcc5',1.9 if j%4 else 13,pts,.38)
 for j in range(193):
  x=(j*971+u*114)%1720-44;y=(j*467+63*sin(91*j)-96*u)%849
  stroke(c,W,(x-1,y),(x+2,y-2),1.2+(j%9)*.39,0,.63+.24*sin(t*2+j))
 for i in range(7):
  x=(i*417+u*(18+27*i))%2160-240;y=576+191*cos(i*81)+30*cos(t*2+i)
  with at(c,x,y,.49+i*.075):
   p=[(-179,-11),(-113,-18),(-34,-26),(46,-14),(134,-18),(218,0),(126,25),(29,70),(3,117),(-66,57)]
   poly(c,'285456',p);line(c,'adcf9a',4,p[:6])
   for a in range(12):
    x0=-119+a*22
    stroke(c,Y if a%3 else D,(x0,-13),(x0*.5,46+15*sin(a*76)),6,.23,.78)
   for a in range(4):stroke(c,W,(-83+a*3,-11),(-78+a*6.7,263+41*sin(a*7+t*4)),2.7,.1,.8)
   line(c,'c89e5e',4,[(-33,-24),(-33,-83),(-3,-138),(30,-90),(30,-19)])
   for a in range(4):stroke(c,H0,(-53+a*10,-36-a*17),(52-a*10,-37-a*17),4,1)
 
H0='f6bd71'
def ravine(c,t,u,v):
 # Aerial flight over loess. Different rays strike the two scarps.
 sky(c,'b96435','773324','482522')
 with at(c,790,315,1.04+.13*u,.143-.286*u):
  def centre(r):return 151*sin(r*8.2+t*.89)+121*sin(r*4.17+1.7)+75*sin(r*13.3+.4)-36
  def river(r,w):return centre(r)+w*(34+75*(r+.62))
  def road(r):return 790*r
  for k in (-1,1):
   for j in range(7):
    q=j/6;shade=(k+1)//2
    outer=[];past=[]
    for i in range(103):
     r=i/44-.95
     d=73+117*q+24*sin(i*.31+j*.63)+30*sin(i*.47+j*.36)+19*sin(i*2.5)
     x=river(r,k)+k*(j*108+d)
     y=road(r)-87*q-62
     outer.append((x,y));past.append((x-k*(d*.46+24),y+31+j*12))
    side=blend('77351c' if shade else '492522','b26635' if shade else '731f18',q)
    poly(c,blend('ba632c' if shade else 'a45723','e5a154',q),outer+[(k*1603,1107),(k*1603,-884)])
    poly(c,side,outer+past[::-1]);line(c,'ffcb75',1.66,outer)
    for i in range(0,82,2):
     x,y=outer[i];xx,yy=past[i]
     poly(c,'71311d' if i%4 else 'e69240',[(x,y),outer[i+1],(xx,yy)],.8)
     stroke(c,'db8143' if i%6 else '4c2b23',(x,y),(xx-7,yy),3.8,.21)
     if i%6==0:stroke(c,Y,(x+11*k,y),(x+57*k,y-42),2)
  list1=[(river(i/56-1,-1),road(i/56-1)) for i in range(153)]
  list2=[(river(i/56-1,1),road(i/56-1)) for i in range(153)]
  poly(c,grad(-71,-462,135,861,'fc9f34','ffe08a','eca132'),list1+list2[::-1])
  line(c,W,4,list1);line(c,H0,3,list2)
  for i in range(131):
   r=(t*.18+i*.724)%2-.74;side=sin(461*i)*.79
   stroke(c,W,(river(r,side),road(r)),(river(r+.044,side),road(r+.044)),2.3)

def storm(c,t,p,land=False):
 # Tall hanging shelf clouds, swept sideways. Sheets of backlit rain move behind the wing.
 sky(c,'051322','859d94' if land else '91b6b7','efe397')
 for j in range(3):
  dx=(1 if land else -1)*139*p*(j+1)
  for i in range(9):
   x=(i*391+dx+194*j)%2760-490
   y=263-118*j+79*sin(i*13+j*41)
   r=176+43*cos(i*98+j)
   col=('457476','244858','0a2438')[j]
   oval(c,'adbb98',x,y+4,r*1.38,r*.54)
   oval(c,col,x,y,r*1.37,r*.54)
   box(c,col,x-201,-176,411,y+187)
   for b in range(4):
    stroke(c,'f3d494',(x-129,y+56+9*b),(x+271,y+61+9*b),3,0,.4)
 for k in range(57):
  x=(k*81+173*p)%2351-341;y=-114+141*sin(k*91+3*t)
  stroke(c,'86c8c7',(x,y),(x+(523 if land else -527),y+656),29-21*cos(k*41),.1,.13)
 flame=bell(t-(16.6 if land else 12.96),.13)+bell(t-(17.68 if land else 14.79),.08)
 if flame>.006:
  x=387 if not land else 1139
  pts=[(x,36),(x-51,193),(x+26,173),(x-26,318),(x+86,306),(x-52,536)]
  for w,a in [(67,.12),(24,.32),(7,.96)]:line(c,W,w,pts,a*flame)
  box(c,'c0e6e1',0,0,1600,918,.26*flame)
 if land:
  # River embankment, bowed poplars and drowned palisade.
  poly(c,'1a3835',[(-24,501),(277,537),(441,493),(637,533),(822,571),(1055,542),(1309,503),(1614,394),(1634,714),(-12,712)])
  for i in range(16):
   x=((126*i-317*p)%1820)-94;y=518+74*cos(i*73)
   with at(c,x,y,.66+.23*sin(13*i),.42+.08*cos(5*t+22*i)):
    line(c,'1b3939',14,[(0,125),(5,-66,-31,-57,18,-172)])
    for k in range(7):
     x0=37*cos(k*32);y0=-186+k*21
     stroke(c,'213634',(6,y0+59),(x0,y0-9),5)
     poly(c,'214740',[(x0-39,y0+32),(x0+21,y0-34),(x0+217,y0-72),(x0+44,y0+19)])
     stroke(c,H0,(x0-15,y0+19),(x0+166,y0-59),2)
  for j in range(87):
   x=19*j
   if abs(x-818)<211:continue
   stroke(c,K,(x,590),(x-35*sin(j*21),508+52*sin(j*83)),12,.63)
   stroke(c,'a28f5a',(x,539),(x+46,535),4)
 else:
  for j in range(6):
   x=-101+347*j-280*p;r=64+39*sin(81*j)
   with at(c,x,527,r):
    poly(c,'1b454b',[(-1,.6),(-.21,-1.2),(.01,-1.35),(.34,-2.97),(.62,-1.4),(.97,-.72),(1.5,-.99),(2.13,.54)])
    for k in range(6):stroke(c,'68988a',(.22+k*.09,-1.64+sin(37*k)),(1+k*.28,.12),.083)
