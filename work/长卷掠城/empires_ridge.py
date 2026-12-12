"""Moving camera over a wall, a rider's gait and a desert caravan."""
from ink import *
from mountains import *
from writing import letters,inscription
from refrain import glint
F='f9d991'

def battlements(c,t):
 q=lin(t,71.59,74.60)
 # World space crest. Project the coping and towers as the lens pitches down.
 v=S(q,.27,.91)
 travel=346+1902*v
 height=811-479*S(q,.36,.95)
 tilt=.86-.54*S(q,.37,.96)
 a,b=sin(tilt),cos(tilt)
 def course(z):return 440*sin(.0022*z)+245*sin(.0041*z+3)
 def profile(z):return 64*sin(z*.0033)-19*cos(z*.0062)
 centre=course(travel+756-130*v)
 def project(x,z,h):
  y=height+profile(travel+420)-h
  d=z-travel
  depth=max(11,b*d+a*y)
  return 800+917*(x-centre)/depth,443+917*(b*y-a*d)/depth
 def P(z,s,h=0):return project(course(z)+s,z,profile(z)+h)
 top=443-917*a/b
 sky(c,'22434b','6d907d','bfa36d')
 clouds(c,t,q*271,top+12,.86,W,.59)
 horizon(c,t,573*v,top+149,2)
 with at(c,800,449,1,-.18*(1-v)):
  c.translate(-800,-449)
  base=project(0,9812,5)[1]
  box(c,grad(0,base,0,1122,'859278','254645','0f2430'),-484,base,2600,2300)
  for j in range(134,0,-1):
   z=56*j
   if z<travel-43:break
   w=z+57
   for k in (-1,1):
    # Chiselled hills fall away from the crest.
    e=course(z)+k*62;ee=course(w)+k*62
    l=project(e,z,profile(z));r=project(ee,w,profile(w))
    edge=project(e+k*(1050+341*cos(.28*j)),z+59,-380-287*cos(j*.21))
    poly(c,('2a5754' if j%4 else '38635a') if k==1 else '152f35',[l,r,edge,project(e+k*1680,z-98,-806)])
    stroke(c,'bcaa72',r,edge,.4+(j%3)*.76,0,.5)
    for i in range(3):
     x=e+k*(202+i*271+62*sin(j*7))
     h=profile(z)-42-i*57
     poly(c,'193232',[project(x-15,z,h),project(x,z,h+37+27*sin(j)),project(x+15,z,h)])
   poly(c,'533a2a',[P(z,-72),P(w,-72),P(w,72),P(z,72)])
   poly(c,'c99451',[P(z,-54),P(w,-54),P(w,54),P(z,54)])
   for k in (-1,1):
    poly(c,'dfb870',[P(z,k*55,24),P(w,k*55,24),P(w,k*73,24),P(z,k*73,24)])
    poly(c,'87633d',[P(z,k*55),P(w,k*55),P(w,k*55,24),P(z,k*55,24)])
    line(c,'ffdf8b',1.46,[P(z,k*71,24),P(w,k*71,24)])
    poly(c,'7c522f',[P(z,k*55,24),P(z+29,k*55,24),P(z+29,k*55,39),P(z,k*55,39)])
    stroke(c,'f1cc78',P(z,k*55,38),P(z+29,k*55,38),2.7)
   if j%12==0:
    poly(c,'8a5936',[P(z,-103),P(z,103),P(z,91,107),P(z,-91,107)])
    poly(c,'533e2b',[P(z,-91,107),P(z,91,107),P(z+99,91,107),P(z+99,-91,107)])
    poly(c,D,[P(z,-21),P(z,21),P(z,21,48),P(z,0,60),P(z,-21,48)])
    for k in range(-4,5):
     poly(c,'dcaa61',[P(z,k*20-6,104),P(z,k*20+6,104),P(z,k*20+6,123),P(z,k*20-6,123)])
    line(c,Y,2,[P(z,-93,85),P(z,93,85)])
    poly(c,'9e4423',[P(z,-21,103),P(z,0,152+15*sin(11*t)),P(z,19,103)])
  haze=cairo.LinearGradient(0,top,0,top+235)
  for u,p in [(0,0),(.42,.59),(1,0)]:haze.add_color_stop_rgba(u,1,.84,.48,p)
  box(c,haze,-450,top,2500,252)
 if q<.6:
  v=S(q,.23,.59)
  # Axle, grooves and receding script.
  with at(c,798-1395*v,436,1.09+.97*v,-1.8+q*6.5):
   for j in range(19):
    with at(c,0,0,1,j*TAU/19):
     poly(c,'502b18',[(-19,0),(17,0),(9,333),(-9,333)])
     stroke(c,Y,(-9,0),(-4,333),3)
   for r,w,col in [(324,62,D),(324,39,'bd7d41'),(324,32,'58341d'),(338,4,Y),(69,41,K),(64,28,Y)]:
    c.arc(0,0,r,0,TAU);tint(c,col);c.set_line_width(w);c.stroke()
   oval(c,'793518',0,0,53)
  for k,ch in enumerate('书同文'):
   letters(c,ch,800+k*279-278+756*v,412,191,W,0,op=S(q,.05*k,.05*k+.09)*(1-v),edge=7)
 else:
  birds(c,t*1.8,1214-663*v,157+85*cos(v*4),1.82,10)
  inscription(c,'秦','长城','',1366,154,S(q,.59,.7))

def gallop(c,t,x,y,scale,rider=False,sable=False,still=False):
 # Four independently phased fetlocks. Weight transfers to each foreleg in turn.
 a=(.067*t if still else t*1.82)*TAU
 h=-132+(1.4 if still else 8.1)*cos(a)
 dark='111e24';fur='432a27' if not sable else '142d33';light='985534' if not sable else '2a5253'
 with at(c,x,y,scale):
  for k in (1,-1):
   for j in (0,1):
    u=(a/TAU+.16*k+.46*j)%1
    xx=72*k;dx=(19 if j else -19) if still else 75*cos(TAU*u)
    X=xx+dx;Y0=-4 if still else -3-48*max(0,-sin(TAU*u))
    M=xx+.43*dx+k*(12+.37*(-Y0))
    col=dark if not j else fur
    poly(c,col,[(xx-26,h-4),(xx+26,h-12),(M+8,-58),(X+6,Y0-8),(X+13,Y0),(X-7,Y0),(M-9,-60)])
    line(c,'c3894a',2,[(M+6,-62),(X+5,Y0-11),(X+12,Y0-3)])
  with at(c,0,h):
   for i in range(6):
    line(c,dark,11-i,[(-86,-25),(-139,-54+i*5,-167,41+i*6,-221,13+19*sin(t*11+i*.3)+i*3)])
   poly(c,fur,[(-91,39),(-145,-36,-64,-67,-27,-39),(28,-26,53,-40,92,-51),(133,-57,120,36,66,43),(7,61,-28,24,-91,39)])
   poly(c,light,[(-103,-13),(-93,-34,-87,-42,-67,-41),(-3,-24),(84,-45),(65,-19),(-62,-29)])
   stroke(c,Y,(-88,-42),(-50,-36),3)
   with at(c,72,-22,1,-.16+.07*cos(a)):
    for j in range(10):
     line(c,dark,8-j*.31,[(21+j*5,-j*9),(-8,-35,-16-4*j,-49-j*7,-41-j*3,-27-6*j+13*sin(a+j*.75))])
    poly(c,fur,[(-47,-4),(4,-48,32,-112,81,-98),(97,-124),(98,-88),(108,-78),(123,-24),(104,-18),(67,-53),(39,41),(2,46)])
    poly(c,light,[(-18,-9),(30,-84),(70,-96),(25,-44),(11,-10)])
    poly(c,light,[(87,-79),(99,-81),(117,-30),(95,-53)])
    line(c,Y,2,[(-19,-13),(23,-82,44,-102,79,-99),(96,-124)])
    oval(c,W,95,-67,3);oval(c,dark,112,-32,3.4)
    line(c,R,5,[(90,-88),(74,-48),(108,-29),(118,-40)])
    line(c,Y,2,[(105,-35),(66,5,-2,-34,-44,-82)])
   poly(c,R,[(-64,-41),(43,-44),(26,4),(-49,-4)])
   line(c,Y,3,[(-64,-38),(-48,-2),(25,5),(46,-42)])
   if rider:
    west=t>105
    with at(c,-4,-48,1,(.51 if west else .08)+.07*cos(a)):
     poly(c,'16443e' if west else D,[(-33,2),(-21,-85),(7,-98),(27,-48),(27,10)])
     poly(c,'b28244' if west else '663322',[(-9,-91),(-48,-77),(-66,-37+8*sin(a)),(-29,-51),(-7,-33)])
     line(c,Y,2,[(-10,-86),(-47,-73),(-65,-38+8*sin(a))])
     oval(c,F,3,-105,13,16);oval(c,D,-5,-115,14,16)
     poly(c,D,[(-19,-121),(16,-121),(23,-106),(-16,-109)])
     stroke(c,'d49955',(13,-72),(67,-51),11,.71)
     line(c,K,13,[(-3,-10),(32,4),(13,68)])
     line(c,Y,2,[(-3,-13),(36,2),(16,66)])
     if west:
      poly(c,'3b2825',[(-19,-98),(-23,-126),(2,-143),(17,-119),(17,-110)])
      stroke(c,Y,(-19,-115),(19,-119),3)
     else:oval(c,D,-13,-132,9,7)
def frontier(c,t):
 a=t-105.53;q=S(a,-.1,1.77)
 from empires_sky import yardang
 yardang(c,t,q)
 for j,col in enumerate(('ecae55','be7639','6d432b','322629')):
  pts=[(i*42,545+89*j+32*cos(i*.26+j+q*(2+j))+17*sin(i*.43+j)) for i in range(-1,42)]
  poly(c,col,pts+[(1712,975),(-42,975)]);line(c,Y,3,pts)
  for k in range(3):line(c,F,1.4,[(x,y+k*10+10) for x,y in pts],.4)
 if a<1.57:
  # Footfalls and swaying cargo of the traders.
  p=S(a,.04,1.54)
  for i in range(11):
   x=i*229-99-436*p
   with at(c,x,648+33*cos(i*1.7),1.05+.17*cos(i)):
    h=-85+6*cos(t*7+i)
    for k in range(4):
     v=sin(t*4.1+k*2+i);d=-54 if k<2 else 56
     line(c,K,10,[(d,h),(d+11*v,-36),(d+31*v,-3),(d+31*v+11,-4)])
    with at(c,0,h):
     poly(c,K,[(-78,0),(-84,-19,-76,-42,-48,-40),(-41,-100,-8,-76,0,-43),(18,-106,39,-71,42,-37),(58,-13,83,-27,72,-72),(91,-66),(99,-3,91,19,53,12),(25,36,-51,31,-78,0)])
     oval(c,K,90,-70,23,11);stroke(c,Y,(73,-59),(71,-23),3)
     box(c,R,-36,-31,67,53);box(c,Y,-30,-20,55,5)
     if i<7:line(c,D,2,[(94,-66),(137,-29,162,-23,186,-38)])
  # The bolts of silk sit astride the near camel. Tilt up into the wind-carved pass.
  with at(c,1141-2554*p,1028+116*p,4.6,-.12+.08*sin(t*4)):
   poly(c,D,[(-127,28),(-82,-63,-105,-111,-49,-119),(8,-178,65,-114,84,-55),(143,-58),(134,26)])
   poly(c,D,[(51,-58),(114,-33,121,-59,110,-113),(133,-116),(154,-21,103,8,61,5)])
   poly(c,D,[(110,-103),(104,-131),(120,-121),(147,-119),(156,-106),(134,-107),(129,-99)])
   line(c,Y,2,[(131,-103),(121,-63),(84,-31)])
   oval(c,Y,129,-115,2)
   for j in range(5):
    with at(c,-47+j*29,-107+11*sin(j),1,.06*(2-j)):
     box(c,('e4bb79','93b391','c67949')[j%3],-14,0,27,114)
     oval(c,'6b4026',-1,0,14,7);oval(c,'d59447',-1,-2,11,5);oval(c,'774221',-1,-2,5,2)
     for k in range(5):
      with at(c,0,19+21*k):
       line(c,'995127',1,[(-11,0),(0,9),(11,0),(0,-9),(-11,0)])
       oval(c,'a33b27',0,0,4);oval(c,W,0,0,2)
   for i in range(3):line(c,'5c3823',3,[(-116,-92+i*7),(-13,-43+i*7),(96,-89+i*7)])
  inscription(c,'汉','河西','',162,153)
 else:
  for i in range(9):gallop(c,t+i*.08,i*237-295+495*(a-1.57),630+33*sin(i),.48,True,True)
  u=lin(a,1.57,3.16)
  gallop(c,t,171+1256*u,763+69*sin(pi*u),1.47+1.18*sin(pi*u),True)
  for j in range(7):
   x=1249+j*673-4531*u
   y=467+363*sin(j*17)**2
   if -1040<x<1839:
    poly(c,'43302c',[(x-142,962),(x,y+25),(x+267,y),(x+207,y+94),(x+336,y+229),(x+598,953)])
    for i in range(6):stroke(c,'cb8150',(x+13,y+31+i*22),(x+209,y+14+i*22),5)
  flecks(c,t*2,135,1,281)
