"""A sentient bronze dragon. The camera whips back along the sightline before the lunge."""
from ink import *
from inscription_ink import chisel,seam
from refrain import glint
G='fac56b';PALE='ffeb9b';IRON='0c2125';CINNABAR='bf2c13';BRASS='aa7339'
def pupil(c,t):
 b=S(t,.11,.58);v=S(t,.58,1.45)
 lid=.086+.887*b-.13*v+.04*bell(t-.58,.1)
 with at(c,0,0,1,.22):
  for i in range(4):
   p=[(-134,23-i*7),(-114,-42-i*8,-1,-82-i*5,97,-52-i*6),(160,-102-i*8),(116,-47-i*8)]
   line(c,('466f62','dca15a','151d21','e57929')[i],12-2*i,p)
  with at(c,0,0,1,0,lid):
   slit=[(-116,38),(-91,-59,19,-41,108,-44),(81,-4,45,60,-116,38)]
   path(c,slit);c.close_path();c.clip();c.scale(1,1/lid)
   box(c,grad(0,-69,1,77,'ec4822','ffef88','d66c1c'),-126,-98,265,188)
   x=10-26*v
   for i,(r,k) in enumerate([(69,'872815'),(65,'fe751c'),(56,'ffcd45'),(42,'aa3215'),(38,'ffb21b')]):
    oval(c,k,x,0,r)
   for j in range(87):
    with at(c,x,0,1,j*TAU/87-.22*t):
     stroke(c,'932b13' if j%2 else 'fff886',(0,57),(2,14+17*sin(5*j)),2.25)
   poly(c,IRON,[(x-3,-60),(x+12,-37,x+17,13,x+4,61),(x-24,27,x-19,-23,x-3,-60)])
   # The golden river reflected in the eye returns in the last shot.
   line(c,W,2.4,[(x-5,-44),(x-13,-8,x+17,-27,x+3,-10),(x-38,16,x+22,21,x-7,49)],.81)
   oval(c,W,x-23,-14,15,9);oval(c,W,x-8,-20,4.4)
  line(c,PALE,2.7,[(-116,38*lid),(-91*lid,-59*lid,19,-41*lid,108,-44*lid)])
  if t>.12:
   glint(c,-19,-7,5+87*bell(t-.56,.128),W)
   with at(c,-19,-6,1,-.23):
    for d in (1,-1):
     stroke(c,'fffccf',(0,0),(138*d,0),2.5,0,.9*bell(t-.43,.085))
def sun(c,t):
 b=S(t,.94,1.52);f=S(t,1.53,2.04)
 box(c,grad(0,0,0,910,'121b23','cd3919','f68a32','1a2826'),0,0,1600,900)
 with at(c,776+43*b,517-132*b,1.35-.43*b+.34*f,-t*.14):
  oval(c,grad(0,-352,0,309,'fff4a1','ffac31','e24618'),0,0,365)
  for i in range(5):
   c.arc(0,0,375+i*14,0,TAU);tint(c,PALE,.8);c.set_line_width((2,5,1,1,2)[i]);c.stroke()
  for j in range(126):
   a=j*TAU/126
   with at(c,0,0,1,a):
    stroke(c,PALE,(382,0),(437+108*sin(j*76)**2,0),5 if j%3 else 15,0,.68)
    stroke(c,'ffb334',(455,1),(908,-14),1+j%5,0,.48)
 for i in range(4):clouds(c,t,361*t+i*552,66+239*i,.96,'482323',.54,i+75)

def coil(c,t):
 # Each row of scales follows the local frame of the winding spine.
 v=t*2.85
 def spine(u):
  a=5.96*u+v*.36-1.37
  x=793+(863-277*u)*cos(a)+83*sin(2*a+v)+523*(1-S(u,-.12,.132))
  y=435+(418-174*u)*sin(a)+95*sin(a*2+v*.84)
  return vec((x,y),(720,540),S(u,.795,1.053))
 points=[spine(i/87)for i in range(88)]
 line(c,'0c2024',151,points)
 for i,(x,y) in enumerate(points):
  u=i/87;dx,dy=spine(u+.004);ang=atan2(dy-y,dx-x)
  with at(c,x,y,1+.22*cos(6*u+v)-.14*S(u,.78,1.),ang):
   poly(c,'102b2c',[(-39,-86),(-113,-160+22*sin(i+v)),(-17,-103),(33,-57)])
   line(c,'f7b345',3,[(-113,-160+22*sin(i+v)),(-17,-103),(33,-57)])
   poly(c,'0a292b',[(-36,82),(-97,38,-97,-42,-31,-85),(50,-77),(45,82)])
   for j in range(-2,4):
    with at(c,4*j*j-26,28*j-10,.85):
     poly(c,('b4561c','1f524e','205257','17413e','103033','82431e')[j+2],[(-37,-18),(-59,-7,-58,14,-34,19),(42,15),(38,-22)])
     line(c,PALE if abs(j)>1 else 'ae7830',2.3,[(-13,-20),(-56,-21,-63,3,-37,18),(3,16)])
   line(c,G,4,[(-55,-83),(-25,-88),(23,-84)])
 for i in range(2):clouds(c,t,-716*t+389*i,691+130*i,1.38,'0e2328',.84,i+141)

def horn(c,t,r):
 # Tapered antler tines, the ridges catch the moving rim light.
 with at(c,102,-105,1,.084*sin(t*5)-.115*r):
  for i,prong in enumerate([
   [(2,66),(60,-116,213,-49,280,-214),(336,-336,405,-267,454,-428),(461,-249,343,-277,310,-157),(268,-47,77,-35,53,101)],
   [(118,-74),(134,-153,79,-171,164,-296),(126,-169,199,-176,158,-77)],
   [(245,-136),(330,-154,436,-85,560,-292),(475,-61,387,-146,206,-71)],
   [(351,-287),(337,-356,284,-351,303,-450),(318,-360,376,-394,381,-291)]]):
   poly(c,grad(0,-27,84,-327,'7b361a','f4a331','ffeaa1','e07b21'),prong)
   line(c,'fff1b4',4,prong[:2])
   if not i:
    line(c,'804020',5,[(28,19),(63,-95,220,-51,297,-186),(338,-270,397,-286,433,-349)])
    for j in range(8):stroke(c,BRASS,(38+23*j,-67-7*j),(76+20*j,-32-7*j),5)

def mane(c,t,r,k):
 for i in range(16):
  q=i/15;phase=t*7.5-3*q+.27*k
  a=-.98+1.97*q+.06*cos(t*7+i)
  with at(c,0,0,1,a):
   m=sin(phase+i*2.18);l=579+110*cos(3.76*i)+78*r;h=-97+108*m
   z=44*sin(phase)
   top=[(95,-128),(273,-113+z,385,83-z,l,h),(l-101,h+109),(l+86,h-5)]
   poly(c,grad(203,0,l,h,'091c23',('123336','104944','1d5351')[i%3],'143031','387764'),top+[(l-99,199+z,288,111,134,66)])
   line(c,'e09032',3,top)
   line(c,'66a388',4,[(188,-16),(310,-24+z,395,125-z,l-20,h+33)],.69)
   if i%2:
    poly(c,grad(311,0,l+79,h,'742a1d','ed521a','ffec8a'),[(222,14),(345,-13+z,462,125-z,l+79,h-13),(477,126-z,386,36+z,222,14)])
    line(c,PALE,3,[(314,20+z),(481,60,531,39,l+69,h)])
 horn(c,t,r)

def visage(c,t,r,k):
 # The lid and forehead contract towards the bridge before the roar.
 f=bell(t-1.53,.145)
 poly(c,IRON,[(-3,-277),(137,-152),(216,-166),(297,-99),(362,-15),(255,106),(192,201),(22,159),(-3,119)])
 for j in range(6):
  with at(c,-15*j,17*j,1,.099*j-.04*r):
   ridge=[(87,42),(217,46,292,9,410+16*j,-48),(342,20),(429,6)]
   poly(c,('245752','0f3434','203c3b')[j%3],ridge+[(345,72,244,96,95,69)])
   line(c,'d4a750',3.2,ridge)
   line(c,'47786f',6,[(160,66),(265,65,336,37,381,6)])
 with at(c,161,-27,.92,-.062*r,.92-.16*f):pupil(c,t)
 line(c,G,4,[(64,12),(130,41,219,9,274,-26),(318,-50)])
 with at(c,20,21*f,1,-.07*r):
  brow=[(3,-55),(88,-210,247,-92,392,-255),(332,-116),(502,-205)]
  poly(c,grad(0,-122,68,-47,'ab2416','fb5a16','ffb338'),brow+[(355,-20,115,-132,3,-55)])
  line(c,'ffdd69',9,brow)
  for j in range(4):
   stroke(c,'fead28',(109+j*43,-135),(119+j*76,-228+22*sin(t*6+j)),14)
  line(c,'ffa42f',3.7,[(10,-41),(148,-104,298,-42,407,-132)])
 poly(c,'0b2429',[(-3,-284),(107,-172),(59,-90),(114,55),(4,112),(-3,17)])
 for j in range(4):
  y=-273+56*j
  poly(c,('236260','0d4445','143232','355c4c')[j],[(0,y),(52-j*5,y+44),(0,y+115),(-1,y+2)])
  line(c,'e1a24d',3,[(0,y),(52-j*5,y+44),(0,y+115)])
 stroke(c,PALE,(0,-142),(0,-224),7)

def roar(c,t,r,k):
 # Closed lip, palate, receding teeth and a lower jaw that pivots down.
 deep=158*r
 poly(c,'270f17',[(-3,88),(198,58),(181,212+deep),(87,299+deep),(-3,314+deep)])
 poly(c,'781914',[(-1,107),(173,80),(123,157),(78,131),(-4,141)])
 line(c,'b04820',21,[(169,89),(175,189,130,272+deep,0,275+deep)])
 with at(c,0,deep):
  for j in range(11):
   w=j/10
   with at(c,14*j,259-76*w*w,1,-w*.65+.11*cos(6*t+j*.6+k*.2)):
    h=143+85*cos(j*3.3)+47*r
    poly(c,grad(0,9,13,h,'0c2929','286058','092129'),[(-36,-18),(42,-16),(4,h*.5,68,h*.75,11,h),(-25,h*.62,-26,h*.6,-36,-18)])
    line(c,G if j%3 else 'd25623',3,[(-12,7),(-19,h*.59,54,h*.64,11,h)])
  poly(c,'144347',[(-4,234),(57,191),(175,145),(146,240),(83,272),(0,281)])
  line(c,'ffb344',7,[(0,280),(44,255,139,263,171,174)])
  poly(c,'c53917',[(-3,258),(44,184,121,224,149,152),(139,250,87,240,-3,258)])
  for j in range(3):
   x=120-30*j
   poly(c,W,[(x,224+j*10),(x+12,167+36*j),(x+25,216+j*12)])
 for j,(x,y,d,w) in enumerate([(18,125,59,21),(46,120,56,22),(113,110,98,45),(157,98,55,27)]):
  with at(c,x,y,w/35,.02):
   poly(c,grad(0,2,38,3,'bc6030','fff3bd','ffedb7'),[(-14,-9),(20,-28),(37,10,16,d*.82,-8,d),(2,d*.48,-4,d*.32,-14,-9)])
 poly(c,'133c3b',[(-3,46),(32,25),(73,57),(140,15),(170,39),(190,86),(196,124),(122,136),(48,152),(-3,136)])
 poly(c,grad(101,19,131,157,'3b7862','15504b','102624'),[(-2,59),(68,73,142,8,176,62),(187,106),(88,105),(-3,146)])
 line(c,'ffb851',7,[(0,139),(58,152,86,117,184,114),(178,84)])
 poly(c,'081b20',[(52,91),(94,88,101,30,142,57),(188,91,107,97,52,91)])
 line(c,G,5,[(53,95),(109,82,104,26,153,62),(182,96)])
 line(c,'7fba8d',3,[(8,123),(60,87,68,112,109,103)])
 for i in range(3):stroke(c,G,(i*25+40,58-8*i),(15+11*i,-2-i*12),5)
 # A travelling wave runs along each whisker. Its lit tip hands off to the title.
 phase=t*6.2+.33*k
 for j in range(3):
  mid=137+111*sin(phase)-40*r+184*(1-S(t,.68,1.11))
  arc=[(91,105+j*8),(306,mid+64,379,-57+127*sin(phase-1.28),529+41*j,-132+108*sin(phase-2)),
       (727,-264+134*cos(phase)+67*j,838,128+57*j,605,156+j*59),(495,167+56*j,471,68+25*j,549,53+j*33)]
  line(c,'2b1415',19-6*j,arc,.69)
  line(c,grad(0,0,710,53,'af3c16','ffe588','f09222','ffdb76'),14-5*j,arc,.95)
  line(c,PALE,4.1-j,arc)

def relief(c,t):
 pull=S(t,.685,1.45);rush=S(t,1.50,1.94);brake=S(t,1.94,2.61)
 v=S(t,.66,1.52);drift=1-S(t,.64,1.47);r=S(t,1.49,1.9)-.68*S(t,1.94,2.91)
 z=1/(.129+.027*t+1.233*pull-.734*rush+.105*brake)
 a=-.148*drift-.184*bell(t-1.31,.235)+.019*sin(t*5)
 x=800-(159*cos(a)+27*sin(a))*drift*z-68*bell(t-1.37,.24)+29*sin(t*4)*v
 y=440-(159*sin(a)-27*cos(a))*drift*z-32*pull-178*rush+31*brake
 if t>.664:sun(c,t)
 if t>.72:coil(c,t)
 for plane in range(3):
  dz=(.08,-.0,-.018-.054*S(t,.82,1.34))[plane]
  pz=z/(1+z*dz)
  with at(c,x,y,pz,a):
   for k in [-1,1]:
    with at(c,0,0,k,0,1):
     (mane,visage,roar)[plane](c,t,r,k)
 if t>1.86:
  with at(c,x,y,z,a):
   for k in (-1,1):
    q=bell(t-1.963,.101)+bell(t-2.724,.116)
    with at(c,k*150,-29,k,-k*.17,1):
     for d in (-1,1):
      stroke(c,'ffff8f',(0,0),(d*324,-3),6,0,.84*q)
     if q>.02:glint(c,0,0,103*q,'fff4a1')
 if t>.78:
  for j in range(2):clouds(c,t,-650*t+801*j,902-j*812,1.23,'06191b',.34*S(t,.78,.98),45+j)

def prologue(c,t,draw):
 if t<3.32:
  box(c,grad(0,0,0,900,'0e1c1c','6f2d18','0e1517'),0,0,1600,900)
  relief(c,t)
  box(c,'10141c',0,0,1600,900,.074*S(t,1.65,1.98))
  if t>.95:flecks(c,t,63,1,26)
  flecks(c,t,113,0,11)
  chisel(c,t)
 if t>2.685:
  a=S(t,2.685,2.946);b=S(t,2.996,3.32)
  pts=seam(t)
  if b<1:
   path1=pts[:max(2,round(20*a))]
   for w,alpha,col in [(33,.45,'973810'),(16,.97,'ea7b1d'),(6,1,'fffece')]:
    line(c,col,w*a+.01,path1,a*alpha)
   if a<1:glint(c,*path1[-1],128*sin(a*pi)+3,PALE)
  if b>0:
   with at(c):
    path(c,[(x-1076*b*(.9+.14*sin(i)),y)for i,(x,y)in enumerate(pts)]+[(x+1084*b,y)for x,y in pts[::-1]]);c.close_path();c.clip()
    from genesis import split
    split(c,t)
  if .02<b<.98:
   for k in (-1,1):
    line(c,G,9,[(x+k*1080*b,y)for x,y in pts])
