"""Night watch, burned granaries and imperial halls."""
from ink import *
from mountains import sky,ridge
from empires_places import haze,winds,F
def workers(c,t,q):
 sky(c,'081526','21404a','da743c')
 for i in range(113):
  x=i*1647%1625;y=i*47%497
  oval(c,'cce3be',x,y,.8+1.28*sin(33*i)**2,a=.58+.28*cos(4*t+i))
 haze(c,854,437,571,'fc9324',.38)
 for j in range(3):
  x=800+(j-1)*522-45*q
  h=365-129*(j%2)
  for k in (-1,1):
   stroke(c,'10252d',(x+k*62,h-62),(x+k*137,797),27,1)
   stroke(c,Y,(x+k*58,h-32),(x+k*139,777),2,.92,.63)
   for i in range(3):
    y=h+117*i
    stroke(c,K,(x+k*(62+i*17),y),(x-k*(76+i*17),y+122),13,1)
    stroke(c,K,(x+k*(62+i*17),y),(x-k*(62+i*17),y),14,1)
    stroke(c,Y,(x+k*(62+i*17),y),(x-k*(62+i*17),y),1.3,1)
   poly(c,'3d3328',[(x-266,h+2),(x+268,h+2),(x+254,h+36),(x-235,h+36)])
   for i in range(9):
    box(c,'d58736',x-238+i*56,h+3,4,28)
   # Short beams, lashings and a sling of stone under a timber gantry.
  h0=h+145+91*cos(2.1*q+j)
  line(c,Y,3,[(x+129,h+2),(x+155,h0),(x+262,h0),(x+244,h+2)])
  box(c,'29363a',x+142,h0-48,129,49)
  box(c,'5c5643',x+142,h0-48,126,8)
  for i in range(6):box(c,Y,x+173+i*11,h0-53,3,56)
 ridge(c,-99*q,681)
def firetown(c,t,q,fire):
 sky(c,'100d1b','411e29','d55328')
 for j in range(13):
  x=j*153-132*q
  h=382-144*sin(15*j)
  haze(c,x,h+92,276,'ee5613',.71)
  for i in range(3):
   fire(c,x+i*71,h+93,1.1+.48*cos(j*44+i),t+i+j)
  x0=x+162
  box(c,'241e25',x-20,h,223,569)
  poly(c,D,[(x-55,h+12),(x+67,h-69),(x+118,h-74),(x+220,h+16)])
  for i in range(4):box(c,'cb4c1a',x+17+i*44,h+43,14,33)
 for i in range(121):
  u=(i*.39+t*.61)%1;x=(159*i-91*t+u*114)%1811-116
  yy=741-u*812
  oval(c,'e83917' if i%2 else 'fac431',x,yy,1.6+i%5,3+i%8,.81-u*.44)
 ridge(c,-14*q,656)
def storm(c,t,q):
 lightning=bell(q-.08,.038)+.76*bell(q-.28,.026)
 sky(c,'102433',blend('42717b','cde0c5',lightning*.86),'a99771')
 for j in range(3):
  y=287-j*96
  pts=[(x, y+27*sin(x*.016+q*2+j)+69*cos(x*.004+j)) for x in range(-25,1661,31)]
  poly(c,['334960','213645','0f222d'][j],pts+[(1697,-108),(-73,-108)])
  line(c,'d2c391',2.2,pts,.44)
 if lightning>.06:
  x=1204-214*q
  zig=[(x,-55),(x-182,130),(x-92,127),(x-341,356),(x-302,361),(x-474,513)]
  for w,k in [(29,.13),(9,.38),(4,1)]:
   line(c,'fff4d8',w,zig,k*lightning)
  haze(c,x-145,185,435,'faf1d1',lightning*.55)
 for i in range(178):
  x=(87*i-1518*q)%1871-121; y=(i*167+500*q)%591
  stroke(c,'c0dcde',(x,y),(x-135,y+88),2.8,0,.41)
 for j in range(3):
  pts=[(x,488+53*j+42*sin(x*.006+j+3*q)) for x in range(-31,1665,31)]
  poly(c,('344d52','173437','112129')[j],pts+[(1727,946),(-41,940)])
  line(c,'c9995a',2,pts,.56)
 ridge(c,-733*q,672)
def hedge(c,t,q):
 sky(c,'10252b','145448','28504d')
 haze(c,784,156,742,'cf9055',.33)
 for i in range(77):
  x=(i*691+46*q)%1800-60
  y=223+25*sin(i*.63)
  stroke(c,'be8057',(x,y+179),(x+8*cos(q*3+i),y),4,.9)
  k=.65+.25*sin(2*i)
  streamer(c,x+8*cos(q*3+i),y,124*k,76*k,t,'6f191d' if x>800 else '11373b',i,12)
 for k in (-1,1):
  with at(c,800,39,k,0,1):
   poly(c,'671e21' if k==1 else '173339',[(10,-73),(879,-69),(862,54),(389,131),(11,86)])
   line(c,Y,3,[(16,78),(388,122),(855,48)])
   for i in range(31):
    y=73+46*sin(.108*i)
    x=23+i*28
    stroke(c,Y,(x,y),(x+19*sin(3*t+i),y+57+17*cos(.2*i)),2.8,0,.71)
def lacquer(c,t,a):
 # A deep, low interior under painted rafters. Pilasters frame a lit timber screen.
 sky(c,'251619','873423','4e1c1d')
 box(c,'6d211d',194,58,1212,502)
 for i in range(17):
  x=264+i*66
  box(c,'fad687',x,133,53,355)
  for j in range(3):box(c,'ad5032',x+13*j,130,5,365)
 for j in range(13):box(c,'7d2f23',251,130+j*29,1130,4)
 for y in (43,101,491):
  box(c,'301a1a',0,y,1600,47);box(c,'c9894d',0,y+7,1600,4)
  for i in range(41):
   x=i*41
   line(c,'dfac5d',2,[(x,y+17),(x+31,y+17),(x+31,y+35),(x+4,y+35),(x+4,y+28),(x+14,y+28)])
 for k in (-1,1):
  for i in range(4):
   u=i/3;x=800+k*(212+538*u*u+u*61*a);w=31+39*u
   h=526+114*u
   box(c,'381e1b',x-w,0,2*w,h)
   box(c,'ab2e1c',x-.63*w,0,1.39*w,h)
   box(c,'d95827',x-.61*w,0,.23*w,h)
   for j in (24,36,94,105,127):
    box(c,'703119',x-w-8,h-j,w*2+16,13)
    box(c,Y,x-w-8,h-j,w*2+16,3)
   if i==2:
    x=x-k*111
    stroke(c,Y,(x,0),(x,149),4,1)
    oval(c,'962110',x,188,51,76)
    for j in range(7):
     u=(j-3)*13
     line(c,F,2,[(x+.44*u,127),(x+1.16*u,144,x+u,235,x+.47*u,249)])
    for j in range(2):box(c,'1d2623',x-37,119+125*j,74,12)
    stroke(c,Y,(x,251),(x+7*sin(t*4),324),7)
 box(c,D,0,528,1600,409)
 for j in range(11):
  y=529+15*j*j
  box(c,'66362c',0,y,1600,3+j)
 for k in (-1,1):
  poly(c,'973121',[(800,511),(800+145*k,511),(800+455*k,940),(800,939)])
  stroke(c,Y,(800+132*k,514),(800+419*k,948),4,1)
  for i in range(7):
   x=800+k*(142+i*92)
   stroke(c,'a76c42',(x,529),(x+k*740,926),2,1)
