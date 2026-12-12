"""The sightline runs north along the avenue. Architectural masses are stylised."""
from ink import *
from capital_blocks import precinct
from mountains import sun
from palace import hall,tower
from writing import letters,stamp
from capital_people import ladies,men,flower_seller

def halo(c,x,y,r,h=Y,a=.8):
 g=cairo.RadialGradient(x,y,0,x,y,r)
 rgb0=rgb(h)
 for k,b in ((0,1),(.28,.64),(.7,.127),(1,0)):g.add_color_stop_rgba(k,*rgb0,b*a)
 box(c,g,x-r,y-r,r*2,r*2)

@lru_cache(12)
def ornament(style):
 # Independent transparent details, never a frame-wide panorama.
 w=1160 if style=='hall' else 450;h=790
 surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h)
 g=cairo.Context(surf);g.translate(w*.5,h-95);g.scale(1.65,1.65)
 if style=='hall':hall(g,0,0,1)
 else:tower(g,0,0,1)
 return surf,w*.5,h-95

def building(c,x,y,s,style='hall'):
 surf,a,b=ornament(style)
 with at(c,x,y,s/1.65):
  c.set_source_surface(surf,-a,-b)
  c.rectangle(-a,-b,surf.get_width(),surf.get_height());c.fill()

def goldleaf(c,x,y,s,a,turn,shade=0):
 with at(c,x,y,s,a,s*(.21+.88*abs(sin(turn)))):
  poly(c,('f5b12d','ffdb6b','e78519','ffeb93')[shade%4],[(0,0),(13,-19,52,-29,95,1),(56,3,49,27,0,0)])
  poly(c,'be551b',[(0,0),(32,-6,54,-11,84,-2),(42,-1),(19,8)],.68)
  line(c,W,2.5,[(0,0),(45,-20,63,-16,93,0)],.85)
  stroke(c,'ffee92',(8,3),(74,-4),2.2)

def gust(c,t,n,strength=1,center=780):
 for j in range(n):
  h=.43+.57*(j%11)/10
  v=(j*.618034+t*(.12+.26*h))%1
  if v>strength:continue
  x=center+sin(j*83.13)*v*1543+120*cos(j*16+t*5)
  y=851-1012*v+121*cos(j*3.4+v*5)
  s=.03+h*h*v*v*.94
  if -115<x<1715:
   goldleaf(c,x,y,s,j+v*6,v*6.8+j,j)

def bloom(c,x,y,r,u,t,angle=0):
 # A chrysanthemum opens by lifting its outer petals while the inner curls unfold.
 with at(c,x,y,r/196,angle):
  for k in range(4):
   a=S(u,.15*k,.50+.16*k)
   n=(31,25,20,16)[k]
   ln=(176,143,98,65)[k]
   shade=('cb531c','ee8a13','ffbf27','f7d03b')[k]
   light=('ffc337','ffe967','fff6ae','ffeb82')[k]
   for j in range(n):
    tilt=TAU*(j+.37*k)/n
    arc=sin(tilt)*a+.14*sin(tilt)*(1-a)
    y0=cos(tilt)*a+(1-a)*.83
    pitch=atan2(arc,y0)
    scale=(.72+.28*a)*(.96+.07*cos(j*7+k)+.023*sin(2*t+j))
    ln2=ln*scale*(.42+.58*a)
    with at(c,16*arc,-13*y0,1,pitch+.074*sin(2*t+j*k)):
     d=ln2
     z=(.37+.67*a)*(15-k*1.77)
     poly(c,shade,[(0,12),(-z*2.7,-d*.4,-z,-d*.91,0,-d),(z*.9,-d*.91,z*1.3,-d*.6,0,12)])
     poly(c,light,[(-3,0),(-z*1.3,-d*.34,-z,-d*.93,0,-d),(z*.31,-d*.86,-z*.46,-d*.55,-3,0)])
     line(c,'ffde66',1.2,[(0,-d),(z*.88,-d*.77,z,-d*.55,3,-d*.36)])
  oval(c,'b44814',0,0,23)
  for j in range(41):
   a=j*2.4;z=3.66*sqrt(j)
   oval(c,W if j%3==0 else 'ffa920',z*sin(a),z*cos(a),3)

@lru_cache(6)
def flower_tile(seed):
 surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,250,250)
 g=cairo.Context(surf);bloom(g,125,125,121,1,seed,seed*1.56)
 return surf

def bud(c,x,y,r,seed=0):
 if r<.3:return
 with at(c,x,y,r/125):
  c.set_source_surface(flower_tile(seed%3),-125,-125)
  c.rectangle(-125,-125,250,250);c.fill()

def flowers(c,t,start,y0,r,side=0):
 # Rows are individually timed. Stalk and flower head share the same breeze.
 for j in range(62):
  x=(j*373)%1760-90
  if side and side*(x-800)<0:continue
  q=j/62
  v=S(t,start+.014*j+sin(j*131)*.164,start+.014*j+.43)
  if v<.015:continue
  y=y0+254*q+47*cos(j*73)
  s=(.40+q*.65)*r*(.89+.27*cos(j*35))*v
  xx=x+s*.28*sin(t*3+j)
  stroke(c,'44624a',(x,y+2.1*s),(xx,y),s*.12,.63)
  poly(c,'426446',[(x,y+1.4*s),(x-s*.94,y+s*.98),(x-s*.37,y+1.62*s),(x,y+1.7*s)])
  bud(c,xx,y,s,j)
 
def watcher(c,x,y,z,t,tilt,blink=0,red=False):
 with at(c,x,y,z):
  if t>=166.14:
   flower_seller(c,t,tilt,blink)
   return
  ladies(c,t,tilt,blink,red)
  with at(c,0,0,1,tilt):
   bud(c,-104,-104,36)
   bud(c,-71,-126,23,2)

def golden_avenue(c,t,P,mag,zmin,near):
 # The road stays open down its centre until the flower front reaches the camera.
 # Each head is planted at a fixed world position. Its tilt follows the lens.
 if t<169.18:return
 run=S(t,169.20,171.46)
 burst=S(t,171.28,174.41)
 finish=S(t,174.31,176.42)
 for j in range(209,-1,-1):
  z=j*12+3
  if z<zmin-15:break
  k=mag(z)
  if z<1375 and t<174.2:break
  if P(0,z,7)[1]>1280 or k<.20:continue
  front=(z-2470+run*1128)/101 if z>=1375 else (z-1375+finish*1590)/118
  if front<-.9:continue
  gap=(49+10*sin(.014*z+1.71))*(1-burst)
  for i in range(-7,8):
   key=j*193+i*19
   xx=i*11+4.7*sin(key*2.787)+1.61*cos(key+t*3.1)
   zz=z+5.3*cos(key*3.745)
   bloom_at=front+.41*cos(.09*z+i*.69)+.35*sin(key*.57)
   r=S(bloom_at,-.57,.83)*S(abs(xx)-gap+6*cos(key*3.31)+9*burst,-5,10)*S(zz,zmin-11,zmin+14)
   if r<.03:continue
   size=(6.9+2.2*cos(key*5.77))*r
   height=size*(.52+.07*sin(key*2)+.15*sin(t*5+xx*.1+.08*z))
   x,y=P(xx,zz,height)
   if y>973+1.3*size*k or x<-1.3*size*k or x>1600+1.3*size*k:continue
   if k*size<1.4:
    stroke(c,'ffdf70',(x-2,y),(x+3,y),k*size,1)
    continue
   # Rosettes lean towards the viewer where the flight levels out.
   with at(c,x,y,size*k,.17*sin(key),size*k*(1-.25*near)):
    oval(c,'9d3813',.07,.24,1.01,.91,.56)
    bud(c,0,0,1.115,key)
def flight(c,t):
 # Continuous descent through the moving grid, then recede over the rooftops.
 p=lin(t,166.14,171.34);q=lin(t,174.02,177.93)
 down=S(p,0,.93)
 rise=S(q,0,1)
 near=down-rise
 pitch=1.21-1.154*down+.83*rise
 a,b=sin(pitch),cos(pitch)
 h=37+3680*(1-down)**2.49+2900*rise**1.71-19*S(t,169.7,170.88)*(1-S(t,173.73,174.58))
 dz=1840-1980*(1-down)**1.16-2520*rise**1.6+378*S(t,170.3,174.8)
 # Cross over the western wards before banking into the centre of the street.
 turn=bell(t-168.26,1.03)
 dx=-568*turn-97*bell(t-169.37,.41)+23*near*sin((t-170.34)*1.86)-327*bell(t-176.35,.87)
 sight=.29*turn-.21*bell(t-170.53,.56)+.14*bell(t-172.48,.87)+.17*bell(t-176.36,1.21)
 roll=-.407*(1-down)**1.72+.234*turn-.192*bell(t-169.83,.52)+.105*bell(t-170.65,.36)+.052*sin(t*1.6)*near-.264*sin(pi*rise)
 f=897-132*bell(t-169.86,.84)+59*bell(t-171.74,.46)
 def P(x,z,height=0):
  d=z-dz
  k=f/max(26,b*d+a*(h-height))
  return (800+(x-dx-d*sight)*k,424+(b*(h-height)-d*a)*k)
 def mag(z):return f/max(26,b*(z-dz)+a*h)
 vx=424-f*a/b
 start=172.4
 # Glowing autumn light reaches the central axis, then spreads across the wards.
 fire=S(t,171.24,175.65)
 box(c,grad(0,-120,0,1020,'0b2025',(0.47,blend('335753','f29041',fire)),blend('0d2429','953627',fire)),-80,-110,1770,1160)
 with at(c,800,450,1,roll):
  c.translate(-800,-450)
  horizon=P(0,3250)[1]
  # A single sunrise. It clears the gate only as the street blossoms.
  dawn=S(t,170.78,173.75)
  if dawn>0:
   x=1009+185*sin((t-172)*.7);y=horizon+315-461*dawn
   halo(c,x,y,538,'ff9a17',.67*dawn)
   sun(c,x,y,221+50*near,False,t)
  clouds(c,t,-151*t,horizon-164,.98,'f8df9b',.42)
  clouds(c,t,81*t,horizon-32,1.74,'e6c686',.28,31)
  # Sculpted cloud banks behind the northern enclosure.
  for j in range(3):
   h0=horizon-25+14*j
   pts=[]
   for i in range(70):
    r=i/69
    u=r*2330-365
    y=h0-(27+14*j)*(sin(15*r-2*j+.45*t)+.46*sin(37*r+11*j)+.2*sin(53*r+j))
    pts.append((u,y))
   poly(c,blend(('35535b','3c615c','23414c')[j],('d5a154','ae6431','79391f')[j],fire),pts+[(2140,horizon+210),(-422,horizon+210)])
   line(c,Y,1.1,pts,.49)
  base=blend('255356','aa4622',fire)
  ground=blend('1b3538','58241c',fire)
  distant=3250
  zmin=dz+max(-4000,(26-a*h)/b)
  def quad(x,xx,z,zz,col,H=0):
   poly(c,col,[P(x,z,H),P(xx,z,H),P(xx,zz,H),P(x,zz,H)])
  top=P(0,distant)[1]
  box(c,grad(0,top,0,1200,base,ground,D),-540,top,2790,max(3,1400-top))
  # The bends in the northern water and tree-covered outer slopes follow the same lens.
  if near<.87:
   for side in (-1,1):
    for j in range(14):
     z=3060-290*j
     if z<zmin+380:break
     if abs(P(side*1505,z)[0]-800)>1120:continue
     ridge=[P(side*(1495+i*99),z+176*sin(i*.62+j*57)+73*cos(i*87.23+j*7),45+36*sin(j*69+i)) for i in range(39)]
     poly(c,blend(('173a3d','113035','285055','385f55')[j%4],('834123','ac5a22','783729','683321')[j%4],fire),ridge+[P(side*5730,z-570),P(side*1384,z-510)])
     line(c,'d5ac61',1.1,ridge,.63)
     for i in range(0,26,3):
      x,y=ridge[i]
      stroke(c,'c99c50',(x,y),(x+side*17,y+28),3,.07,.35)
   arc=[P(-4690+80*j,3080+167*sin(.19*j)+71*sin(.52*j)) for j in range(118)]
   line(c,'366b64',26*mag(3110),arc);line(c,'a3c1a2',1.86,arc)
  quad(-1715,1715,max(-152,zmin),distant,ground)
  avenue=blend('ae7738','f4b436',S(t,166.35,170.3))
  quad(-88,88,max(-152,zmin),distant,avenue)
  for j in range(91):
   z=36*j-140
   if z<zmin+24 or z>2510:continue
   for k in range(3):
    x=64*sin(78*j+96*k)
    line(c,'ffec8b' if k else 'd38532',.65*mag(z),[P(x,z+k*11),P(x+12*cos(j*128+k),z+k*11+5)])
  for side in (-1,1):
   for x in (65,76,88,92):
    line(c,W if x==88 else 'd79832',1.91,[P(side*x,max(-152,zmin)),P(side*x,3050)])
  golden_avenue(c,t,P,mag,zmin,near)
  precinct(c,t,P,mag,(dx,dz,h),quad,zmin)
  for row in range(9,-1,-1):
   for side in (-1,1):
    for j in range(5):
     v=row*253+219-46*j
     if v<zmin+48:continue
     k0=mag(v)
     xx,yy=P(side*92,v)
     if not -130<xx<1730:continue
     lamp=S(t,166.35+v*.00114,166.61+v*.00114)
     line(c,K,3*k0,[P(side*92,v),P(side*92,v,31)])
     xx,yy=P(side*92,v,30)
     if lamp>.05:bud(c,xx,yy,(5+6*lamp)*k0,j)
     if k0>1.4:
      oval(c,Y,xx,yy-12*k0,1.36*k0)
      for k1 in (-1,1):
       line(c,'995523',1.15*k0,[(xx,yy+19*k0),(xx+k1*6*k0,yy+13*k0),(xx+k1*6*k0,yy+7*k0)])
  # Pass under a bridged gate once, catching its eaves above the lens.
  if dz<1818 and P(0,1818,99)[1]<1200:avenue_gate(c,P,mag,1818,t)
  if vx>0:birds(c,t,1322-226*(t-169),vx-117,1.7,9,D,-1)
  if near<.76:
   for side in (-1,1):
    x0,y0=P(side*1498,84)
    x1,y1=P(side*1498,2542)
    line(c,Y,2.9,[(x0,y0),(x1,y1)])
  # Atmospheric depth across the distant rooftops.
  haze=cairo.LinearGradient(0,top-40,0,top+165)
  for pos,alpha in ((0,0),(.2,.33),(.52,.15),(1,0)):haze.add_color_stop_rgba(pos,1,.83,.43,alpha)
  box(c,haze,-400,top-51,2460,219)
 if t<170.05:
  clouds(c,t,-523*t,131,2.6,'d3ddc3',.35*(1-S(t,167.1,169.9)))
  clouds(c,t,706*t,816,2.4,'e9d291',.39*(1-S(t,167.1,169.81)),17)
  op=S(t,166.4,166.9)*(1-S(t,169.1,169.8))
  if op>.01:
   letters(c,'朱雀大街',176,300,65,'ffdd94',0,vertical=True,op=op,edge=5)
   stamp(c,'长安',103,237,35,op)
 if 169.7<t<175.1:
  u=S(t,170.78,171.81)*(1-S(t,173.51,174.48))
  flowers(c,t,170.3,693+282*(1-u),142)
  if u>.01:
   w=S(t,171.49,173.65)
   watcher(c,493-1181*(1-u)+113*w,411+57*(1-u),1.71+.29*u+.51*w,t,.073-.226*u-.134*w,bell(t-171.73,.101),True)
 if t<167.2:gust(c,t,96,1-S(t,166.42,167.16))
 if t>169.6:gust(c,t,104,S(t,169.6,171.71))
 if t>175.1:
  u=S(t,175.1,177.44)
  for i in range(93):
   j=sin(i*433.31)
   x=800+j*(460+361*u)
   y=536+318*cos(i*875)-u*283*sin(t+i*54)
   bud(c,x,y,u*(8+8*sin(i*443.4)),i)
  if t>176.54:
   for i in range(46):
    v=S(t,176.54+.014*i,177.72+.014*i)
    ang=i*2.399963
    x=800+(349+697*v)*cos(ang);y=450+(312+341*v)*sin(ang)
    bud(c,x,y,v*v*(186+90*sin(i*78+t)),i)

def avenue_gate(c,P,mag,z,t):
 # Timber gateway, simple brackets, tiled ridge with brass finials.
 k=mag(z)
 def bar(x1,x2,h0,h1,col):
  poly(c,col,[P(x1,z,h0),P(x2,z,h0),P(x2,z,h1),P(x1,z,h1)])
 for side in (-1,1):
  for i in (91,68):
   x=i*side
   bar(x-4,x+4,0,66,'862615')
   bar(x-1,x+1,0,66,'c85020')
   for y in (9,49,52,56):bar(x-6,x+6,y-1,y+1,'cf8b3a')
   bar(x-8,x+8,0,7,'18282a')
   bar(x-11,x+11,57,64,'7b2617')
   line(c,Y,1.2*k,[P(x+side*9,z,52),P(x,z,52),P(x-side*11,z,61)])
 for y in (59,71):
  bar(-114,114,y-3,y+3,'762214')
  bar(-116,116,y+2,y+3,'f5ac43')
 for j in range(-24,25):
  x=j*4.4
  bar(x-1,x+1,62,68,'e49236')
 ridge=[P(x,z,86+13*(x/94)**8) for x in range(-94,95,4)]
 eaves=[P(x,z,72+14*(x/127)**8) for x in range(-127,128,4)]
 poly(c,'163438',ridge+eaves[::-1])
 line(c,'ffdf84',1.6*k,ridge);line(c,'ffc45b',1.3*k,eaves)
 for j in range(43):
  x=j/21-1
  line(c,'51746a',.69*k,[P(x*93,z,86+12*x**8),P(x*127,z,72+13*x**8)])
 for side in (-1,1):
  x,y=P(side*54,z,52)
  if -128<x<1728 and -194<y<1032:
   line(c,K,1.8*k,[P(side*54,z,61),(x,y)])
   bud(c,x,y,9*k,side)
   for j in range(4):
    stroke(c,'e6af45',(x+j*k,y+8*k),(x+j*k+2*k*sin(t*4),y+17*k),.65*k)

