"""棋子与团扇，铜钱与城门，海如山，纸上生羽。"""
from ink import *
from mountains import sky,sun,water,peaks,rushes,trail
from writing import letters,inscription,stamp
from palace import eave
from refrain import glint
from swift import surge
F='ffe09c'
IVORY='faedc0'
B='10212a'
T='174644'
def circle(c,x,y,r,h,w=2,a=1):
 c.new_path();c.arc(x,y,r,0,TAU);tint(c,h,a);c.set_line_width(w);c.stroke()
def petal(c,x,y,s,col,sd):
 with at(c,x,y,s,sd):
  for k in range(5):
   with at(c,0,0,1,k*TAU/5):
    poly(c,col,[(0,1),(-17,-5,-16,-24,-3,-23),(0,-20),(6,-31,20,-15,0,1)])
    stroke(c,F,(0,-2),(1,-16),1.8)
  oval(c,Y,0,0,4)
def silkfan(c,t,r):
 with at(c,0,0,r):
  box(c,'6d311b',-8,99,16,337)
  stroke(c,F,(-4,106),(-4,410),3)
  oval(c,K,0,0,159)
  oval(c,'f7d093',0,0,154)
  circle(c,0,0,151,'ae5433',3)
  circle(c,0,0,140,'932d25',1.1)
  line(c,'6f352b',5,[(-92,109),(-84,54,-12,88,44,-31),(63,-73,103,-48,112,-87)])
  line(c,'713927',3,[(19,5),(32,-41,-14,-46,-7,-104)])
  for k,(x,y) in enumerate(((-73,68),(-45,52),(8,31),(27,-43),(73,-58),(-8,-82),(3,-41))):
   petal(c,x,y,.63+.32*cos(k),R,k)
  for j in range(5):stroke(c,'ba442c',(-91+j*4,-72),(-91+j*4,-32),2.1,1)
def witness(c,t,a):
 # A fictional woman of the playhouse. Three-quarter face, eyes following the fan.
 h=S(a,.21,1.61)
 with at(c,812+94*h,365+18*sin(3*t),1.32+.43*h,-.11+.10*h):
  poly(c,'181925',[(-129,124),(-249,-116,-160,-235,45,-207),(197,-183,196,68,137,122),(219,190,163,302,236,362),(-141,350),(-85,172)])
  poly(c,'c97b48',[(-71,93),(64,56),(60,197),(-106,256)])
  poly(c,'ffcd88',[(-49,115),(51,59),(43,198),(-104,187)])
  poly(c,'0c2e33',[(-62,153),(-240,218,-319,187,-435,543),(418,582),(348,242,344,191,81,164),(22,207)])
  poly(c,'287064',[(-41,198),(-226,195,-228,306,-276,418),(-211,397),(-46,289),(37,232)])
  poly(c,'247169',[(95,193),(328,218,269,336,352,449),(195,378),(74,236)])
  for s in (-1,1):
   for j in range(9):
    with at(c,s*(136+44*(j%3)),248+59*(j//3)+6*cos(j),.91):
     petal(c,0,0,.68,'af3926' if j%2 else 'e99b55',j)
  line(c,F,27,[(-132,164),(-53,179,-42,252,65,297),(120,356)])
  line(c,'9e251e',17,[(-132,164),(-53,179,-42,252,65,297),(120,356)])
  line(c,IVORY,21,[(95,173),(30,201),(22,254)])
  line(c,Y,5,[(-192,200),(-114,243,-87,358,-28,414)])
  for j in range(7):oval(c,F,34+j*9,266+j*8,4.5)
  with at(c,0,0,1,.13-.24*h):
   # Low central part, crescent temple, blunt chin. Three-point changes of light.
   outer=[(-114,-36),(-104,-121,16,-159,97,-105),(127,-54,106,27,58,82),(33,111,11,120,-18,119),(-46,118,-76,83,-85,53),(-103,14)]
   poly(c,'f5bf89',outer);line(c,B,3,outer)
   poly(c,'c27752',[(-106,-46),(-85,-11),(-70,37),(-26,111),(-44,105),(-80,60)])
   poly(c,'ffe2aa',[(-78,-74),(-21,-116),(86,-95),(80,-47),(-13,-39)])
   poly(c,'ffe7b8',[(8,-3),(69,-14),(58,36),(20,70),(-28,45)])
   poly(c,'d87655',[(3,-13),(71,-30),(63,-4),(22,-2)])
   poly(c,'bb634b',[(-91,-26),(-32,-24),(-27,-8),(-72,1)])
   for i in range(2):
    x,y=(-54,-12) if i==0 else (46,-21)
    blink=1-.98*bell(a-1.18,.087)-.65*S(a,1.92,2.75)
    with at(c,x,y,.95 if i==0 else -1.18,.11 if i==0 else -.13,1):
     line(c,'49252c',4,[(-29,-22),(-1,-40,1,-15,28,-20)])
     poly(c,IVORY,[(-26,-5),(2,-14*blink),(17,0),(4,7*blink)])
     oval(c,D,(1-2*i)*(7-11*h),-3,7,max(.4,8*blink))
     oval(c,IVORY,(1-2*i)*(8-11*h),-6,1.6,max(.1,blink*2))
     poly(c,'331b24',[(-36,-10),(-18,-3-8*blink),(4,-2-9*blink),(24,2),(4,-4*blink),(-22,-1)])
     stroke(c,'ac5844',(-13,6),(13,7),1.5)
   poly(c,'d27754',[(-17,-13),(-33,33),(-24,43),(-2,37)])
   stroke(c,'ffefbe',(-16,-12),(-29,36),5)
   stroke(c,'733531',(-23,41),(-13,42),2.8)
   poly(c,'ba201f',[(-41,66),(-24,58),(-17,61),(-12,57),(14,63),(-1,66),(-12,76),(-26,74)])
   stroke(c,'732122',(-32,65),(7,64),2)
   stroke(c,'fb7851',(-20,70),(-8,69),2)
   hair='171b24'
   poly(c,hair,[(-120,31),(-169,-5,-166,-147,-83,-176),(16,-237,161,-148,143,-38),(140,16),(91,51),(105,-78,24,-61,-18,-130),(-22,-89,-87,-100,-103,-25)])
   for k in range(14):
    line(c,'8e6141',1,[(-134,k*3-62),(-124,-180+k*4,-36,-151+k*3,-19,-174+k*4)],.63)
    line(c,'ac7652',1,[(-20,-174+k*3),(33,-140+k*4,111,-191+k*6,133,-43+k*4)],.65)
   oval(c,hair,61,-167,89,68);oval(c,hair,-76,-178,69,43)
   for j in range(7):circle(c,63,-177,36+j*4,'815638',1,.44)
   stroke(c,Y,(-189,-151),(176,-183),6,.8)
   for i in range(6):
    x=-137+i*49
    petal(c,x,-138-23*sin(i*1.73),1.36-.49*cos(i),R if i%3 else 'e89540',i)
    oval(c,F,x+14,-119,6.6)
   for j in range(4):
    x=121+j*14;dx=17*sin(6*t+j*.16)
    line(c,Y,1.8,[(x,-133),(x+12,-36+j*14),(x+dx,61+18*j)])
    oval(c,R,x+dx,70+18*j,6,13)
   oval(c,'f0a966',97,13,12,23);oval(c,Y,95,39,9)
   line(c,F,2,[(95,41),(84+11*sin(t*4),92)])
   oval(c,'72ab91',84+11*sin(t*4),109,11,17)
  p=S(a,.25,1.75)*(1-S(a,2.06,3.16))
  with at(c,-52-216*p,119+179*p,1,.19-.62*p):
   silkfan(c,t,1.18)
def rumour(c,t):
 q=t-229.4;v=S(q,0,.49)
 sky(c,'231f28','992a22','df783a')
 # A lacquer screen folds behind the performer. Its facets catch the footlights.
 for i in range(8):
  x=230+144*i; y=61+33*(i%2)
  box(c,'64201f',x,y,142,849)
  box(c,grad(0,y,0,901,'e5a558' if i%2 else 'f2cb7c','c1724a','5c211d'),x+9,y+10,125,791)
  for j in range(5):
   xx=x+33+35*cos(j*13+i);yy=157+j*134
   line(c,'713228',3,[(x+19,yy+109),(x+9,yy+45,xx,yy+76,xx+45,yy+16)])
   petal(c,xx+45,yy+16,.64,'b7321a' if i%2 else 'a23224',j)
 for j in range(3):
  y=86+j*44
  line(c,'64191a',46,[(-20,y+271),(290,y+271,327,y-14,751,y-170),(1181,y-14,1294,y+214,1642,y+274)])
  line(c,Y,2,[(-20,y+293),(290,y+293,327,y+8,751,y-148),(1181,y+8,1294,y+236,1642,y+296)])
 for k in (-1,1):
  x=800+592*k
  for j in range(10):
   box(c,'4a201d',x-240+j*42,-6,12,915)
   stroke(c,Y,(x-241+j*42,79),(x-241+j*42,680),2)
  for j in range(6):box(c,B,x-290,86+j*135,520,11)
  line(c,Y,2,[(x,0),(x,102)])
  for j in range(6):
   oval(c,'a2261c',x-29+11*j,170,28,64)
   line(c,'db973e',1,[(x-52+j*13,124),(x-86+j*20,170,x-52+j*13,222,x-47+j*13,222)])
  for j in range(2):box(c,B,x-41,105+j*116,82,13)
  for j in range(6):stroke(c,Y,(x-7+j*3,231),(x-8+j*3+8*sin(t*4),297),2)
 witness(c,t,q)
 if q<.54:
  for k in (-1,1):
   x=800+k*(339+921*v)
   oval(c,D,x,353,465)
   oval(c,'141d21' if k<0 else 'ebc375',x-12,342,435)
   circle(c,x-11,348,425,Y,7)
   oval(c,'5d6653' if k<0 else IVORY,x-197,159,77,46)
 if q>1.58:
  # Rumours are seen only behind a fan and travelling strips of gauze.
  s=S(q,1.58,2.81)
  for i in range(8):
   y=133*i-49
   with at(c,(32+i*119)%286+2196*s-370,y,1,.21):
    streamer(c,0,0,2009,91,t,'7d1a1b' if i%2 else 'a6241c',i,69)
  stamp(c,'传言',1339,239,51,S(q,1.54,1.97)*(1-S(q,2.5,2.9)))
 for i in range(36):
  x=(i*87+q*131)%1870-129;y=(i*72+q*116)%1087-81
  with at(c,x,y,1,t*4+i):oval(c,'f79763',0,0,9,4,.75)
def cash(c,x,y,r,angle,d,word=False):
 with at(c,x,y,r/203,angle):
  with at(c,0,0,max(.05,abs(d)),0,1):
   c.new_path();c.arc(0,0,199,0,TAU)
   c.rectangle(-51,-51,102,102)
   c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
   fill(c,grad(0,-201,0,200,'ffdf82','ad652b','efb952'))
   for rr,w,col in [(198,9,B),(190,6,F),(167,6,'7d4c23'),(158,3,F)]:
    circle(c,0,0,rr,col,w)
   for m,col in ((53,'7d411c'),(61,F)):
    line(c,col,6,[(-m,-m),(m,-m),(m,m),(-m,m),(-m,-m)])
   if word:
    for text,px,py in [('名',0,-112),('利',0,112)]:
     letters(c,text,px,py,98,'753317',0)
    for k in (-1,1):
     with at(c,112*k,0,.91,0):
      line(c,'80481d',6,[(-4,-45),(-28,-45),(-28,41),(26,41),(26,-23),(-11,-23),(-11,16),(9,16),(9,-6)])
def gate(c,t,scale,open_,armies):
 # A mountain pass backed by the shore. Two roof tiers and crenellation.
 sky(c,'182036','607581','d1b67c')
 for k in range(3):
  for j in range(18):
   x=(j*178-156*t*(k+1))%2110-300
   y=57+77*k+42*sin(j*35+k)
   stroke(c,'d6baa0',(x,y),(x-222,y+37),7+8*sin(j)**2,0,.3)
 for j in range(14):
  x=45+124*j;h=211+77*sin(43*j)-108*cos(.57*j)
  poly(c,'223e47',[(x-111,568),(x+12,h-7),(x+78,h),(x+141,445),(x+219,644)])
  poly(c,'537074',[(x+12,h-7),(x+78,h),(x+25,h+26),(x-87,491)])
  stroke(c,Y,(x+11,h-7),(x-75,432),3,0,.72)
 from ink import birds
 birds(c,t,1023-(t-235)*139,111,1.28,11,D)
 with at(c,800,459,scale):
  c.translate(-800,-465)
  box(c,'412728',-260,472,2120,235)
  for i in range(10):
   y=481+21*i
   stroke(c,'966649',(-16,y),(1608,y),1.6,1)
   for j in range(25):
    x=73*j-51*(i%2);stroke(c,'94603b',(x,y),(x,y+20),1)
  for i in range(29):
   x=i*62-77
   box(c,'422e26',x,438,44,49);box(c,Y,x,438,45,3)
  for j in range(3):box(c,Y,0,481+j*7,1600,2)
  box(c,B,525,282,550,182)
  for j in range(9):
   x=569+58*j
   box(c,R,x,304,18,154);box(c,F,x,306,2,147)
   if j<8:
    for k in range(3):box(c,'c17338',x+23+12*k,322,6,87)
  with at(c,800,439):
   eave(c,369,-125,83)
   box(c,B,-235,-202,470,65)
   for j in range(-4,5):box(c,R,j*50,-221,17,81)
   eave(c,293,-206,76)
   box(c,Y,-144,-92,288,83);box(c,B,-140,-88,280,75)
   letters(c,'山海关',0,-53,65,F,0,space=1.14)
  box(c,'372121',-600,691,2690,669)
  for k in (-1,1):
   with at(c,800,686,k,0,1):
    poly(c,'9e6741',[(7,-223),(110,-183),(128,4),(162,5),(130,-227)])
    poly(c,'1f282b',[(88,4),(274,-4),(662,356),(135,386)])
  poly(c,D,[(688,711),(688,595),(686,441,913,441,912,595),(912,718)])
  for k in (-1,1):
   with at(c,800,699,k,0,1):
    n=103-98*open_
    box(c,'852a1c',106-n,-122,n,122)
    for j in range(5):stroke(c,Y,(106-j*n/5,-114),(106-j*n/5,-8),2)
  line(c,Y,4,[(688,707),(688,595),(686,441,913,441,912,595),(912,708)])
  for k in (-1,1):
   for j in range(4):
    x=800+k*(351+j*112)
    stroke(c,K,(x,466),(x,257-59*sin(j)),4,.8)
    streamer(c,x,261-59*sin(j),135,76,t,'a9281b' if k<0 else 'c77827',j,32)
  if armies:
   for j in range(4):
    for k in range(11):
     phase=(t*1.23+j*.26)%1
     z=.24+.78*phase
     x=800+(k-5)*43*z*(1+1.21*phase)
     y=636+262*phase
     with at(c,x,y+2*cos(t*19+k),z):
      poly(c,B,[(-18,32),(-17,-45),(11,-45),(19,29)])
      oval(c,'784530',0,-53,11,14)
      poly(c,D,[(-19,-56),(0,-77),(18,-55)])
      stroke(c,A,(-19,-56),(17,-56),2)
      oval(c,Y,0,-75,3)
      if k in (2,8):
       stroke(c,D,(12,0),(12,-181),4)
       streamer(c,12,-176,109,61,t,'d49139',j,10)
       streamer(c,12,-188,137,12,t,R,j,-3)
def pass_scene(c,t):
 q=t-232.48
 if q<1.06:sky(c,'4f201e','941d1a','482727')
 else:
  gate(c,t,1.05+.53*S(q,1.19,2.57)-.58*S(q,2.58,3.57)+.67*S(q,3.7,4.73),S(q,2.92,3.24),q>3.06)
 if q<2.51:
  scatter=1-S(q,.91,1.61)
  if scatter>.01:
   for i in range(29):
    u=(i*.458+t*.79)%1
    cash(c,(i*189+u*371)%1930-175,u*1532-210,(43+113*abs(sin(i)))*scatter,t+i,sin(i+5*t))
  # The rectangular hole of a cast coin becomes an aperture on the gate tower.
  p=S(q,.98,2.31)
  r=53+268*S(q,0,.32)+3220*p**3
  cash(c,796,397+45*p,r,-1.54*(1-S(q,0,.76)),1,True)
  glint(c,723+r*.17,148,63+78*bell(q-.57,.16))
 if q>2.3:
  inscription(c,'清','入关','1644',145,162,S(q,2.3,3.12))
 if q>4.19:surge(c,t,1990-1851*S(q,4.22,4.81),1241-603*S(q,4.23,4.81),3,q*1.32)
def junk(c,t,x,y,s,angle):
 with at(c,x,y,s,angle):
  poly(c,'341d18',[(-314,-130),(-230,-85,170,-68,336,-162),(283,-52),(201,0),(-227,-4)])
  poly(c,'85301c',[(-298,-103),(-187,-85,149,-45,313,-137),(261,-61),(168,-20),(-212,-22)])
  for j in range(5):line(c,'e6a455' if j%2 else D,2.3,[(-301+12*j,-122+j*15),(-125,-47+j*5,163,-57+j*7,326-j*13,-153+j*20)])
  for i in range(17):
   h=-62+24*sin(pi*i/18)-.076*i*i
   box(c,D,-189+i*26,h,13,10)
  for i in range(2):
   a=-266+358*i
   box(c,B,a,-171,128,62)
   box(c,'a5321e',a+7,-164,114,49)
   for j in range(7):box(c,Y,a+12+15*j,-154,6,24)
   box(c,'49271d',a-15,-177,158,12);box(c,Y,a-19,-177,162,3)
  oval(c,F,268,-106,13);oval(c,K,271,-106,9)
  line(c,Y,5,[(303,-124),(426,-201)])
  for i,(a,h,w) in enumerate([(-196,334,189),(140,367,196),(-7,481,254)]):
   z=18*sin(4*t+i)
   line(c,D,8,[(a,-91),(a+11,-h-42)])
   line(c,'924122',2.1,[(-278,-134),(a+11,-h),(327,-142)])
   streamer(c,a+14,-h-35,119,23,t,R,i,-8)
   pts=[]
   for j in range(9):
    u=j/8
    y=-h+(h-156)*u
    xx=a+36-79*u+z*sin(pi*u)
    ww=w*(.39+.57*sin(1.81*u+.33))
    pts.append(((xx-.46*ww,y),(xx+.54*ww,y+38*cos(u+1))))
   poly(c,'a7381d' if i!=2 else 'e9a859',[a1 for a1,b1 in pts]+[b1 for a1,b1 in pts[::-1]])
   for j,(p0,p1) in enumerate(pts):
    if j:
     l,r=pts[j-1]
     poly(c,'fde1a5',[l,r,(p1[0],p1[1]-11),(p0[0],p0[1]-5)],.35)
    line(c,'4c2922',3.3,[(p0[0]-9,p0[1]),p1])
   line(c,Y,2.7,[p[1] for p in pts])
   line(c,'442e1c',4,[p[0] for p in pts])
  for j in range(9):
   xx=-121+j*31;yy=-114-24*abs(sin(j+1))
   stroke(c,D,(xx+6,-85),(xx,yy),11)
   oval(c,D,xx,yy,6)
   poly(c,Y,[(xx-7,yy-3),(xx,yy-12),(xx+7,yy-3)])
def sea(c,t):
 q=t-237.19;v=S(q,1.36,2.84)
 sky(c,'081a26','86a3a5','e8a459')
 # Layers of storm clouds above a low coastline. Wind drives the rain past the sails.
 for j in range(3):
  col=('526a77','223d4c','132835')[j]
  y=222-j*91
  pts=[(i*24,y+41*sin(.14*i+j+q)+18*cos(.57*i-2*q)) for i in range(-1,71)]
  poly(c,col,pts+[(1680,-60),(-40,-60)])
  line(c,'d0dad6',1.6,pts,.52)
 for j in range(184):
  x=(126*j+515*q)%2117-274; y=(j*77+339*q)%589-26
  stroke(c,'e7ede4',(x,y),(x-184,y+62),1.8,0,.33)
 for i in range(6):
  x=(i*679+78*q)%2014-187
  poly(c,'14363e',[(x-176,497),(x-98,456),(x-77,459),(x-39,389),(x+6,393),(x+17,437),(x+87,493)])
 if v>0:
  for j in range(2):
   peaks(c,1014+108*j-469*v,156*q,581 if not j else 384,
         [('21494c','69857d','edb96b'),('142c30','406463','ec9551')][j],14+j,True)
 water(c,t,941,492,973)
 for j in range(5):
  x=352*j-86+q*139
  junk(c,t+j,x,523+30*sin(j),.19+.15*abs(cos(j)),.04*cos(t*5+j))
 z=1.09+.3*S(q,0,1.22)-.88*v
 x=264+561*S(q,-.38,1.46)+116*v;y=652+33*(sin(q*6)-v)-88*v
 junk(c,t,x,y,z,-.101+.101*sin(q*5.31))
 surge(c,t,x+274*z,y-91*z,.87*z,t)
 for j in range(3):
  surge(c,t,(j*727-462*q+502)%2177-225,906+105*sin(q*3+j),1.03+.38*cos(j),t+.3*j,('16343a','275353','102733')[j])
 if q<2.34:inscription(c,'清','澎湖','1683',1390,164,1-S(q,1.39,2.34))
def shutter(c,t,z):
 for k in (-1,1):
  with at(c,800+k*(946-951*z),-61,k,0,1):
   box(c,'3c231e',0,0,944,1070)
   box(c,'251f20',23,0,855,1060)
   box(c,'ad7349',32,0,799,753)
   box(c,'735035',55,24,758,696)
   # Interlocking squared meander through silk-paper transoms.
   for j in range(7):
    for i in range(6):
     x=62+j*106;y=42+i*109
     box(c,'bc9567',x,y,100,98)
     line(c,'392520',9,[(x+2,y+52),(x+54,y+52),(x+54,y+5),(x+107,y+5),(x+107,y+108),(x+8,y+108),(x+8,y+81),(x+80,y+81),(x+80,y+34)])
     stroke(c,'e8b867',(x+2,y+56),(x+48,y+56),1.6)
   for j in range(21):
    w=117+j*24;line(c,'512f22',5,[(w,839),(w,926),(w+13,891)])
   for j in range(7):stroke(c,'d2833f',(j*3.5,106),(j*3.5,1024),1.1,1,.56)
   box(c,'4a2118',12,0,70,1100)
   for j in range(6):box(c,'d39252',26+9*j,0,2,1030)
   oval(c,'573021',105,525,57);circle(c,105,524,52,Y,4)
   oval(c,Y,107,525,27);oval(c,D,107,535,12)
   circle(c,107,593,44,'3e2b23',12);circle(c,106,593,42,'efd084',4)
 if z>0:box(c,'121620',0,0,1600,934,.22*z)
def page(c,x,y,z,a,t,writing=True):
 with at(c,x,y,z,a):
  w=52*sin(t*3.9)
  p=[(-174,-145),(-33,-145+w,111,-145-w,179,-137),(165,139),(33,139-w,-122,139+w,-191,138)]
  poly(c,'efd6a0',p);line(c,'c7914f',4,p)
  if writing:
   letters(c,'清风',29,-22,81,B,0,vertical=True)
   stamp(c,'山河',-47,57,16)
   for j in range(12):
    stroke(c,'9d6d49',(-91,-89+15*j),(-112,-97+15*j),5)
def desk(c,t):
 q=t-241.73;v=S(q,.76,1.96)
 shutter(c,t,1)
 glow=cairo.RadialGradient(411,603,37,411,603,701)
 glow.add_color_stop_rgba(0,1,.64,.21,.69);glow.add_color_stop_rgba(1,1,.42,.13,0)
 box(c,glow,0,0,1600,904)
 box(c,'261f1b',0,668,1600,260)
 box(c,'9e522b',0,668,1600,17)
 for i in range(9):
  x=950+36*sin(i*24);y=637-28*i
  box(c,'481f17',x,y,382,31)
  box(c,'eec688',x+14,y+4,352,21)
  for j in range(4):stroke(c,'986742',(x+16,y+7+j*4),(x+362,y+7+j*4),1,.5)
 for i in range(2):
  box(c,'693117',265+i*46,421,45,235)
  box(c,'c36029',269+i*46,421,35,234)
  oval(c,F,290+i*46,422,21,8)
  with at(c,290+i*46,421,1,.1*sin(9*t+i)+v*1.13):
   poly(c,'ffad38',[(-8,0),(-24,-38,8,-42,11,-101),(-6,-48,31,-23,7,0)])
   oval(c,W,0,-19,8,23)
  box(c,D,217,630,176,37)
 # A gust levers a leaf free from the pile.
 for i in range(10):
  h=lin(q,.72+.125*i,2.8+.12*i)
  if h>0:
   x=1094-1291*h+187*cos(i*6.2)
   page(c,x,536-651*sin(pi*h)*(.61+.41*cos(i*3))+.23*i,.27+.038*i,-.28+TAU*h+i,t+i,False)
 s=S(q,.1,2.6)
 fill_frame=S(q,2.67,3.11)
 page(c,1066-315*s+49*fill_frame,503-131*s+78*fill_frame,1.21+.63*s+4.19*fill_frame,(-.17+.54*cos(s*5))*(1-fill_frame),t)
 for i in range(23):
  a=(q*.91+i*.33)%1;y=211+(i*144)%470
  stroke(c,F,(1780-2091*a,y),(2160-2091*a,y-57*sin(pi*a)),2,.5,.34*v)
def wing(c,u,side):
 # Shoulder leads elbow and wrist. The distal feathers lag the power stroke.
 a=u-.08*side
 p=(-39,-4)
 x1=-65+side*68+35*sin(a)
 y1=-19-99*cos(a)
 x2=x1+side*36+39*sin(a-.56)
 y2=y1-89*cos(a-.56)
 x3=x2-136+11*sin(a)
 y3=y2-121*cos(a-1.02)
 cols=('e7c585','f9e7b0','fbf1ce') if side==1 else ('73988e','b2c5aa','cfd6b2')
 for i in range(15,-1,-1):
  s=i/15
  xx=L(x1,x2,s);yy=L(y1,y2,s)
  ax=L(-85,x3,s**.75)-165*(1-s)
  ay=L(y1+51+57*cos(a),y3,s)-51*sin(pi*s)
  d=18*(.81+.19*sin(s*pi))
  poly(c,cols[i%3],[(xx,yy-d),(ax+57,ay-d,ax-9,ay-12,ax-38*s,ay),(ax-7,ay+18,xx-52,yy+d,xx+13,yy+3)])
  stroke(c,'ac8354',(xx,yy),(ax-28*s,ay+1),1.4,0,.72)
 poly(c,cols[1],[(60,-10),(x1+57,y1+17),(x2+18,y2),(x2-92,y2+9),(x1-116,y1-3),(-81,18)])
 line(c,cols[2],13,[(38,1),(x1+54,y1+33),(x2+14,y2),(x3+21,y3)])
 for i in range(8):
  x=L(x1+40,x2+9,i/8);y=L(y1+10,y2,i/8)
  stroke(c,cols[i%3],(x,y),(x-84,y+15),18,.01)
def swan(c,t,x,y,z,angle):
 pulse=t*5.79
 with at(c,x,y+12*sin(pulse),z,angle):
  wing(c,pulse,1)
  for i in range(8):
   poly(c,('ebc683','eae8bc','faf0d4')[i%3],[(-61,-30+i*6),(-196-20*sin(i),-36+i*8),(-107,9+i*4)])
  poly(c,'f9e7b0',[(-159,-31),(-38,-86,35,-36,87,-42),(133,-45,221,-74,287,-61),(309,-78,338,-80,355,-57),(357,-38,344,-32,311,-39),(264,-40,189,-21,141,-16),(25,4,7,88,-159,-31)])
  poly(c,'8bb3a0',[(-121,-9),(-56,30,51,7,109,-17),(24,27,-11,67,-121,-9)])
  line(c,'fff8e1',7,[(32,-43),(132,-19,245,-81,304,-60)])
  stroke(c,'cc9c55',(49,12),(294,-41),4)
  oval(c,B,332,-55,6);oval(c,W,334,-57,1.5)
  poly(c,'d58123',[(351,-60),(399,-37),(350,-41)])
  stroke(c,K,(354,-45),(399,-37),4)
  poly(c,D,[(339,-59),(355,-64),(356,-46),(340,-48)])
  wing(c,pulse,-1)
def flight(c,t):
 e=lin(t,244.84,248.1)
 sky(c,'14203b','925169','f5ae52')
 sun(c,830,378,303,True,e*.6)
 # A flock passes above the cloud deck. Arcs in the sky prefigure the bronze mirror.
 for j in range(4):circle(c,830,378,318+11*j+15*e,F,1.7 if j!=2 else 4,.56)
 for i in range(48):
  x=(i*214.6-261*e)%2010-310;y=50+(i*83.14)%612
  stroke(c,'ffdda1',(x,y),(x+58+254*(i%4)/4,y-1.5),2+i%4,0,.32)
 for j in range(5):
  x=-e*(158+136*j)+660
  y=587+77*j
  color=('f8ce8a','ba7768','955361','472d49','1c273d')[j]
  for i in range(8):
   xx=(x+313*i+214*cos(j*331))%2480-456
   h=y+67*cos(i*7+j*12)
   with at(c,xx,h,1.03+.23*cos(i*32+j)):
    poly(c,color,[(-344,108),(-239,-19,-194,18,-131,29),(-119,-90,39,-111,64,-20),(173,-49,190,48,258,53),(368,45),(358,338),(-344,342)])
    line(c,'ffdf96',4,[(-271,54),(-239,-4,-171,8,-131,29),(-119,-90,39,-111,64,-20),(173,-49,190,48,258,53)],.89)
    for k in range(3):
     a=63-11*k
     line(c,F,2.1,[(8-a,8),(8-a,-a*1.35,8+a,-a*1.1,8+a,8),(45,59,-81,22,-91,103)],.68)
 for i in range(6):
  u=(e*1.2+i*.47)%1
  swan(c,t+i*3.5,87+1504*u,596-397*u-96*cos(i),.09+.09*sin(i*.85)**2,-.19)
 if e>.045:
  q=lin(e,.045,1)
  z=.26+1.05*S(q,0,.42)-.71*S(q,.58,1)
  swan(c,t,235+1451*q,652-522*q+38*sin(7*q),z,-.24-.11*sin(q*7))
 clouds(c,t,-1120*e,951,1.53,'392135',.86,56)
 if e<.38:
  a=S(e,0,.38)
  with at(c,800,450-72*a,6.03-.71*a,.1*a):
   for k in (-1,1):
    with at(c,k*(121+202*a),0,k,-.53*a,1):
     poly(c,'efd19a',[(-123,-168),(-27,-107,157,-214,178,-134),(173,154),(5,156,-44,117,-126,148)])
     if k==1:letters(c,'清风',-92,-22,81,B,0,vertical=True)
     else:
      with at(c,-74,57,-1,0,1):stamp(c,'山河',0,0,16)
      for j in range(12):stroke(c,'9d6d49',(-30,-89+15*j),(-9,-97+15*j),5)
 flecks(c,t,69,0,69)
def episode(c,t):
 with at(c):
  if t<232.48:rumour(c,t)
  elif t<237.19:pass_scene(c,t)
  elif t<241.73:
   sea(c,t)
   if t>239.53:shutter(c,t,S(t,239.53,241.53))
  elif t<244.84:desk(c,t)
  else:flight(c,t)
draw=episode
