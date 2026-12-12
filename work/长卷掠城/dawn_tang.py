"""From a slit of daylight to a glancing pass over the imperial precinct."""
from ink import *
from capital_city import halo
from capital_gallery import lotus

def passage(c,t):
 # Fixed rows of bays, with a lateral slip before the last beam clears.
 q=lin(t,138.05,139.62); run=q**1.64
 swing=sin(pi*q)
 offset=109*swing*sin(q*5.1)
 x=800+145*swing*sin(4*q); y=440+67*swing+122*S(t,139.31,139.62)
 def P(u,h,k):return x+(u-offset)*k,y-h*k
 def depth(z):return 550/max(60,z-2780*run)
 d=depth(2780)
 if d>4.7:return
 # The bright outer court is seen between actual floor, soffit and walls.
 for h,col in ((299,'102124'),(-159,'241819')):
  poly(c,col,[P(-483,h,d),P(483,h,d),P(483,h,6),P(-483,h,6)])
  for i in range(-6,7):
   line(c,'925332' if h<0 else '5b3e29',3,[P(i*76,h,d),P(i*76,h,6)])
 for side in (-1,1):
  poly(c,'0b171b',[P(side*432,-170,d),P(side*432,305,d),P(side*432,305,6),P(side*432,-170,6)])
  for h in (-144,-123,199,224,270):
   stroke(c,'864c2a',P(side*415,h,d),P(side*415,h,6),2*d,6/d)
  poly(c,'e99734',[P(side*304,-159,d),P(side*121,-159,d),P(side*55,-159,5),P(side*175,-159,5)],.26)
 for i in range(27):
  k=depth(2780-109*i)
  if k>4:break
  line(c,'643923',1.65*k,[P(-431,-159,k),P(431,-159,k)])
  if i%4:continue
  with at(c,x-offset*k,y,k):
   box(c,'381811',-500,-316,1000,81)
   for h,col in ((-309,Y),(-291,'893724'),(-252,'581b0d'),(-236,'d4792d')):
    box(c,col,-480,h,960,5)
   for j in range(-9,10,2):lotus(c,j*43,-273,27)
   for side in (-1,1):
    with at(c,side*399,0,side,0,1):
     box(c,grad(-49,0,48,0,'e17e30','a22f19','4b1611','251718','0c1719'),-49,-266,99,412)
     for r in range(4):
      box(c,'38160e',-120+15*r,-248+13*r,236-30*r,18)
      box(c,'e3a348',-115+15*r,-248+13*r,230-30*r,3)
     box(c,'171818',-66,125,133,36);box(c,Y,-66,126,132,4)
     for h in (-170,101):
      for j in range(3):box(c,'ce8331',-49,h+6*j,98,2.8)
      poly(c,'ffbe50',[(-18,h+6),(-3,h-13),(11,h+6),(-3,h+23)])
      oval(c,'aa2812',-3,h+5,6)
     line(c,'ffbd49',3,[(-96,-245),(-96,-130)])
     oval(c,'ae321b',-96,-124,23,38);oval(c,'f29131',-99,-124,17,36)
     for j in (-1,0,1):box(c,'ffa941',-100+6*j,-158,2,62)
     stroke(c,'972715',(-96,-87),(-95,-59),7,.8)
     if k<1.6:halo(c,-96,-125,97,'ff731b',.29)
 # Two lacquer strokes race ahead, seen in reflection between the columns.
 for side in (-1,1):
  head=S(t,138.12,139.28)
  tail=S(t,138.86,139.56)
  if head<=tail:continue
  def brush(i,w):
   u=L(head,tail,i/50)
   k=L(d,4,(1-u)**1.68)
   h=158-42*sin(pi*u)**2
   return P(side*(121+46*sin(10*u+2.5*side)+w*37*(.9+.16*sin(29*u))*S(i,0,9)*(1-S(i,31,50))), -h,k)
  poly(c,'761e12',[brush(i,1.42) for i in range(51)]+[brush(i,-1.42) for i in range(50,-1,-1)],.66)
  poly(c,'e62a14',[brush(i,1) for i in range(51)]+[brush(i,-1) for i in range(50,-1,-1)])
  for n in (-1.26,-.74,-.48,.51,1.15):
   line(c,'ff8541',3 if n<0 else 2,[brush(i,n) for i in range(41+int(n*5))])
  halo(c,*brush(0,0),67,'ff4b13',.83)

def hall(c,x,y,scale,skew,hero=False,base=0):
 # Oblique projection of an open pavilion. Centreline runs along the ridge.
 with at(c,x,y,scale):
  def P(u,v,h):return u-skew*v,.145*skew*u-.245*v-h
  def face(col,*p):poly(c,col,[P(*a) for a in p])
  def edge(col,w,*p):line(c,col,w,[P(*a) for a in p])
  def slab(u,v,h,v1,b,col,dark):
   face(col,(-u,v,h),(u,v,h),(u,v,b),(-u,v,b))
   face(dark,(-u,v,h),(-u,v1,h),(-u,v1,b),(-u,v,b))
   edge('ffdd7f',4,(-u,v1,h),(-u,v,h),(u,v,h))
  # Platform, parade court and retaining wall share the same ground plane.
  face('a45025',(-407,-31,-131),(407,-31,-131),(407,-293,-131),(-407,-293,-131))
  if base:
   slab(407,-293,-166,227,-base,'69251b','412321')
   for j in range(7):
    h=-178-(base-187)*j/7
    edge('853519',2,(-406,-294,h),(406,-294,h))
   for u in range(-3,4):
    a=105*u
    face('271c1b',(a-36,-294,-base),(a+36,-294,-base),(a+29,-294,-220),(a-29,-294,-220))
    edge('ba5722',6,(a-37,-294,-base),(a-30,-294,-214),(a+30,-294,-214),(a+37,-294,-base))
   edge('e79434',7,(-407,227,-base),(-407,-293,-base),(407,-293,-base))
  slab(407,-293,-131,227,-167,'6e2414','431f19')
  for j in range(14):
   v=-49-j*18
   edge('d7822e',2,(-403,v,-131),(403,v,-131))
  for j in range(-12,13):edge('cf7129',2,(33*j,-30,-131),(33*j,-292,-131))
  for i in range(-12,13):
   u=i*32
   if abs(u)<100:continue
   edge('4d1d18',10,(u,-292,-131),(u,-292,-101))
   edge('efac48',4,(u,-292,-107),(u+(32 if i<12 and i!=-4 else 0),-292,-107))
  slab(365,-28,16,227,-139,'992e18','4e241e')
  for j in range(5):edge('af4320',2,(-365,-28,-14-j*22),(365,-28,-14-j*22))
  for j in range(4):slab(385-5*j,-42+j*6,39-9*j,234,26-9*j,'e9a444','62301c')
  for off in (-230,0,230):
   span=55+25*(off==0)
   for i in range(15):
    v=-44-12*i;h=38-11*i
    face('ffd870',(off-span,v,h),(off+span,v,h),(off+span,v-12,h),(off-span,v-12,h))
    face('6d2c17',(off-span,v-12,h),(off+span,v-12,h),(off+span,v-12,h-11),(off-span,v-12,h-11))
   for s in (-1,1):
    u=off+s*span
    edge('f6b755',9,(u,-42,43),(u,-230,-125))
  slab(315,31,202,199,37,'622016','211d21')
  for side in (0,1):
   n=10 if not side else 4
   for i in range(n+1):
    u=-314+i*62.8*(1-side); v=44*i*side
    if i<n:
     for j in range(5):
      a=(j+1)*10;f=u+(1-side)*a;g=v+side*.72*a
      edge('f09535' if not side else 'a34726',5,(f,g,72),(f,g,151))
    edge('361718',21,(u,v,46),(u,v,192));edge('b93417',13,(u+4,v,48),(u+4,v,174))
    edge('ffa743',3,(u+9,v,41),(u+9,v,143))
    for j in range(3):
     r=12+j*8;h=158+j*12
     edge('152d2a',14,(u-r,v,h),(u+r,v,h));edge('f3af4d',3,(u-r,v,h+3),(u+r,v,h+3))
  def roof(w,b,r):
   # Pegged ridge tiles, turned corners and chiwei silhouetted against dawn.
   def e(a,v=0):return (w*a,v-27,b+abs(a)**7*(22+17*abs(1-v/127.5)**4))
   def crest(a):return (.67*w*a,95,b+r+8*a**6)
   face('33241a',e(-1),crest(-1),crest(1),e(1),e(0))
   side=[P(*e(-1,i*5)) for i in range(52)]
   poly(c,'55402c',side+[P(*crest(-1))])
   for i in range(1,51,2):edge('c6822d',2.7,crest(-1),e(-1,i*5))
   line(c,'5a2414',14,side);line(c,'ffdc6e',5,side)
   lip=[P(*e(i/44)) for i in range(-44,45)]
   ridge=[P(*crest(i/44)) for i in range(-44,45)]
   poly(c,grad(0,-b-r-15,0,-b,'fff8a5','ffc245','e07a17','783511'),ridge+lip[::-1])
   for i in range(-54,55):
    a=i/54
    line(c,'ffe383' if i%3 else 'ae4817',2.5,[P(*crest(a)),P(*e(a))])
   for path0,col,n in ((lip,'552416',16),(lip,'ffd15f',7),(ridge,'a9441b',12),(ridge,'fff18a',7)):
    line(c,col,n,path0)
   for s in (-1,1):
    with at(c,*P(*crest(s)),s,0,1):
     poly(c,'a04717',[(-18,5),(4,-8,-17,-38,-26,-44),(27,-42,31,-8,13,5)])
     line(c,'ffe88a',5,[(-14,0),(1,-6,-7,-35,-22,-41),(2,-40,24,-15,15,3)])
    with at(c,*P(*e(s)),s,0,1):
     stroke(c,'ffe992',(-14,6),(16,-20),8)
     line(c,'5d261a',2,[(-19,6),(-19,61)])
     oval(c,'d93f0f',-19,49,9,15)
  roof(418,201,107)
  if hero:
   slab(238,44,356,187,297,'391919','191718')
   for i in range(-6,7):
    u=i*39
    edge('da4215',13,(u,44,300),(u,44,350));edge('ffc953',3,(u+6,44,301),(u+6,44,348))
   for i in range(5):
    v=44+35*i
    edge('77251a',12,(-239,v,300),(-239,v,352));edge('db721d',3,(-243,v,300),(-243,v,352))
   roof(327,352,114)

@lru_cache(4)
def skyline(i):
 f=cairo.ImageSurface(cairo.FORMAT_ARGB32,3200,766);c=cairo.Context(f)
 c.scale(1.25,1.25);c.translate(0,428)
 g=random.Random(709+i)
 a,b,gold=(('c27639','cb8448','ffe99c'),('994721','984f25','ffcb5d'),('652f28','50261d','f29337'),('341b20','1a2023','c26327'))[i]
 box(c,a,0,-5,2600,216)
 for n in range(69):
  x=37*n;y=-g.randint(6,92);w=g.randint(38,90)
  tiers=6 if n in [9+i*4,16 if i==0 else 28+i*12,54-i*5] else 1+int(g.random()>.83)
  if tiers>3:w=53
  box(c,a,x-w*.67,y,w*1.34,104)
  for j in range(tiers):
   box(c,b,x-w*.68,y-31,w*1.36,45)
   for k in range(-4,5):
    box(c,gold,x+k*w*.13,y-22,.041*w,14)
   pts=[(x+w*k/10,y-31-19*(k/10)**6) for k in range(-10,11)]
   poly(c,b,pts+[(x+w*.45,y-62),(x-w*.45,y-62)])
   line(c,gold,2.7,pts);line(c,gold,3,[(x-w*.52,y-66),(x+w*.52,y-66)])
   w*=.91;y-=43
  if tiers>3:
   line(c,b,4,[(x,y-12),(x,y-78)])
   for k in range(4):oval(c,gold,x,y-30-9*k,6-k,2)
 return f

def sweep(c,t,inside):
 lift=S(t,139.22,139.77);sail=lin(t,139.58,141.20)
 out=S(t,140.78,141.24)
 u=.46*lift+.54*sail
 # The first beat is the escape from the corridor. On 大唐 the arc widens
 # above the roofs and only then does the rim of the sun clear the ridge.
 dawn=S(t,140.04,140.83)
 wider=1-.198*dawn
 y=401+149*lift-166*sail+49*out+109*dawn
 box(c,grad(0,-43,0,y+20,'15393b','644435','d26227','ffbc44','ffef99'),-10,-6,1628,928)
 halo(c,668,y-200,614,'ffc834',.67)
 for i in range(8):
  a=201*i-186-89*u
  poly(c,'ffe979',[(a,-2),(a+18+i*6,-2),(a+370,y+12),(a+167,y+12)],.09)
 if dawn>0:
  sx=920-148*sail
  sy=y-115-252*dawn
  # The shallow arc doubles as the bright edge of the top roof.
  rad=250
  halo(c,sx,sy,764,'ffb128',.70*dawn)
  with at(c,sx,sy):
   for j in range(39):
    a=-.55*pi+j*.049
    with at(c,0,0,1,a):
     w=10+9*sin(j*21.3)
     poly(c,'ffe878',[(-5,-rad),(3,-rad),(5*w,-1100),(-2*w,-1100)],(.025+.07*(j%3==1))*dawn)
   oval(c,grad(0,-233,0,202,'ffffde','ffeb84','ffb635'),0,0,rad)
   for j in range(4):
    c.arc(0,0,rad+7+5*j*j,pi,TAU)
    tint(c,'ffe882',.80/(j+1));c.set_line_width(2.8 if j==0 else 1.6);c.stroke()
   for j in range(10):
    d=-206+j*29
    a=(rad**2-d**2)**.5
    line(c,'ffc840',1.3,[(-a,d),(a,d)],.45)
 clouds(c,t,-223*u,y-222,.69,'ffe292',.57,126)
 for i in range(4):
  with at(c,-108-(84+188*i)*u,y+79*i+(-110+53*i)*(1-lift)+68*i*sail,.8):
   c.set_source_surface(skyline(i),0,-428*1.25);c.paint()
  if i==1:clouds(c,t,-338*u,y+30,.54,'ffbe47',.68,4)
 x=1170-403*u
 level=y+8+105*sail
 with at(c,x,level,(.72+.16*u)*wider):
  court=[(-1114,21),(1130,164),(962,614),(-1249,389)]
  poly(c,grad(0,25,0,381,'d58937','994721','5c261b','371c19'),court)
  for j in range(20):
   yy=146+18*j
   line(c,'c46e2c',2,[(-1101,yy-121),(1104,yy+96)],.54)
   line(c,'5a1b15',3,[(-900+93*j,64+9*j),(-615+93*j,496+9*j)],.53)
  for j in range(-1,2):line(c,'de8235',6,[(-92+127*j,133),(206+127*j,505)])
 for side in (-1,1):
  hall(c,x+side*(414+85*u)*wider,level-58+side*39,(.40+.09*u)*wider,.22+.44*u,base=416 if side<0 else 358)
 hall(c,x,level,(.74+.16*u)*wider,.19+.51*u,True)
 halo(c,x+195-519*sail,level-382-28*u,152,'ffde53',.39)
 if dawn>.01:
  halo(c,x-92,level-372,390,'ffdc57',.56*bell(t-140.51,.132))
  halo(c,x-75,level-353,181,'fff6ad',.41*bell(t-140.61,.22))
 if lift>.01:
  birds(c,t,415+946*sail,195-52*sail,.62,6,'4b241b')
 # Parallax of lower tiled rooftops; a gilded frieze carries the eye indoors.
 for i in range(4):
  xx=1017*i-118-1620*u-93*dawn
  if -692<xx<2430:hall(c,xx,804+329*lift+73*sail+51*dawn-69*(i%2),1.30,.29+.72*u)
 if out>0:
  v=S(t,140.949,141.208)
  with at(c,2202-3054*v,0,1,-.025):
   box(c,grad(-128,0,168,0,'231715','96321c','591a12','191819'),-165,-93,330,1230)
   for j in (-1,1):box(c,Y,j*125,-49,6,1042)
   for i in range(6):lotus(c,0,i*185,73)
   with at(c,152,0,1):
    c.rectangle(0,-125,3104,1270);c.clip()
    c.rotate(.025);c.translate(-2202+3054*v-152*cos(.025),152*sin(.025))
    # The next shot is exposed as a still behind the passing girder.
    inside(c,141.17)

def through(c,t,inside):
 q=S(t,139.072,139.51)
 if t>=139.072:
  sweep(c,t,inside)
  box(c,'ffb338',0,0,1600,900,1-q)
 else:box(c,grad(0,342,0,513,'d34717','ffbd42','ffd478'),0,0,1600,900)
 if t<139.62:passage(c,t)
 if t>=138.47:flecks(c,t,64,0)
