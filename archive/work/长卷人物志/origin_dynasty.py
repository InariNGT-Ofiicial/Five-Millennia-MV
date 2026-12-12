"""Fire, silk, the last blaze on the terrace, a line cast over water."""
from origin_dawn import *
from origin_relay import bronze

def loom(c,t):
 v=S(t,29.38,31.47)
 for j in range(25):
  x=71*j-35
  z=52*cos(j*pi)*sin(8*t)
  stroke(c,'40231d',(x+z,-12),(x-z,942),16,.97,.62)
  for b in range(3):stroke(c,'f9d289',(x+z+b*4,-12),(x-z+b*4,942),2,.95,.9)
 for j in range(16):
  y=857-54*j
  if v*18<j:continue
  u=lin(18*v-j)
  w=min(1,u)*1670
  with at(c,1600 if j%2 else 0,y,-1 if j%2 else 1,0,1):
   box(c,R if j%3 else BR,-19,-28,w,56)
   for i in range(4):stroke(c,'db873b',(-19,-26+i*14),(w,-26+i*14),2.6,1)
   for k in range(int(w/66)):
    x=66*k
    if (j+k)%2:poly(c,'8b2f1e',[(x,-27),(x+58,-27),(x+58,27),(x,27)])
    else:
     for i in range(4):stroke(c,'c77844',(x+34+i*4,-26),(x+35+i*4,28),3)
    for d in (-1,1):line(c,H,4,[(x,0),(x+29,d*22),(x+63,0)])
    oval(c,'e6ad64',x+33,0,8,6)
   if u<1:
    poly(c,K,[(w-314,-42),(w+32,-29),(w+192,0),(w+33,36),(w-320,48)])
    stroke(c,Y,(w+182,0),(w-221,-28),6,1)
    glint(c,w+156,0,59)
def villages(c,t):
 u=S(t,28.1,29.79);v=S(t,31.06,32.95);ash=S(t,32.76,34.35)
 from origin_city import settlement
 if t<31.35:
  settlement(c,t,u,v)
  box(c,grad(0,519,0,903,'683e27','35241d','141b1d'),-8,515,1634,438)
  for i in range(3):
   for j in range(10):
    x=((j*267+88*i)-v*311*(i+1)-u*455*i)%2190-215
    y=578+i*86+37*sin(8*j)
    if -175<x<1760:hut(c,x,y,.52+i*.3+.11*sin(92*j+i),True)
  with at(c,800,661,1.22+.28*u):
   for k in (-1,1):
    with at(c,k*(344+95*u),0,-k,0,1):
     shoulder(c,0,68,1.8,t,INK,False)
     # Tall feathered ritual masks rimmed by the forge.
     for j in range(9):
      x=21*j-87
      poly(c,JADE,[(-13,-280),(x-16,-390-21*sin(j)),(x,-457+11*cos(j)),(x+11,-385),(6,-281)])
      stroke(c,Y,(0,-290),(x,-444),2)
     poly(c,MAR,[(-67,-307),(-39,-329),(34,-329),(79,-262),(43,-192),(-49,-212)])
     for i in (-1,1):
      arc(c,5+i*31,-276,21,0,TAU,Y,4)
      oval(c,W,5+i*31,-276,11,7)
      stroke(c,Y,(5+i*64,-257),(5,-233),4,1)
     stroke(c,Y,(0,-295),(15,-221),9)
     with at(c,34,-165,1,.14+.74*sin(t*5)):
      stroke(c,K,(0,0),(118,-46),77,.65)
      stroke(c,Y,(36,16),(113,-13),3.5)
      stroke(c,'d28441',(101,-34),(230,-88),13,.79)
   bronze(c,.89)
   for i in range(-2,3):flame(c,59*i,-166,.88+.5*cos(i*2),t,i)
  halo(c,800,349,469,'ff981e',.42)
  for j in range(17):walker(c,121*j-80,876,.57+.22*cos(88*j),t*.78+j*.27,j)
 else:
  from origin_travel import lane
  lane(c,t)
 if 29.46<t<31.62:
  with at(c,0,1016*(1-S(t,29.46,30.15))-1017*S(t,31,31.62)):
   loom(c,t)
 if ash>0:
  box(c,'121c20',0,0,1600,900,.87*ash)
  halo(c,672,435,333,'fb9723',.52*ash)
  for i in range(102):
   p=ash**1.7
   x=L((i*57)%1600,696,ash)+(123-92*p)*sin(i*13)
   y=L(563+271*cos(i*45),414,ash)+111*(1-ash)*cos(i*44+t)
   stroke(c,Y,(x,y),(x+36-19*ash,y-4),4,0,ash)
  glint(c,682,415,239*ash)
 cinders(c,t,93)

def citadel(c,t):
 u=S(t,34.29,36.41);v=S(t,35.92,37.52);w=S(t,37.4,38.95)
 from origin_city import conflagration
 conflagration(c,t,u,v,w)
 # Leave the imperial seat empty; the wind alone moves the hanging jade.
 if 35.94<=t<37.43:
  from origin_travel import staircase
  staircase(c,t)
 else:
  lowcourt(c,t,v,w)
 finial(c,t,u,v,w)

def lowcourt(c,t,v,w):
 with at(c,806+213*w,672-177*w,1.07-.28*v+.36*w):
  for i in range(4):
   y=92*i;wide=347+i*115
   box(c,K,-wide,y,wide*2,106)
   for j in range(6):
    line(c,BR if j%2 else Y,3,[(-wide,y+j*6),(wide,y+j*6)])
   for j in range(-10-i*3,11+i*3):
    box(c,'843a22' if j%2 else BR,j*33-12,y+49,27,48)
    line(c,Y,2,[(j*33-9,y+84),(j*33,y+56),(j*33+8,y+85)])
  hall(c,0,-19,.94,False)
  if v>0:
   for j in range(17):
    x=j*53-417;s=v*(.72+.93*abs(sin(j*6)))
    flame(c,x,14,s,t,j)
    if j%3==1:flame(c,x,101,s*.68,t+.2,j)
  for j in range(14):
   stroke(c,K,(72*j-467,129),(72*j-467,-39),8,1)
   oval(c,Y,72*j-467,-39,6)
  line(c,H,5,[(-480,-13),(488,-13)])

def finial(c,t,u,v,w):
 if t<36.38:
  with at(c,790-1549*S(t,35.59,36.37),461+75*u,1.72-.65*u,-.05):
   box(c,D,-77,-63,154,173)
   box(c,'662c22',-51,-61,101,163)
   for i in range(7):stroke(c,H,(i*15-45,-57),(i*15-45,109),2,1)
   poly(c,K,[(-211,-111),(137,-111),(222,-59),(-185,-59)])
   line(c,Y,4,[(-211,-111),(137,-111),(222,-59),(-185,-59),(-211,-111)])
   for j in range(-5,6):
    x=38*j
    with at(c,x,-56,1,.11*sin(t*4+j*.29)):
     stroke(c,Y,(0,0),(0,149),1.6,1)
     for i in range(10):oval(c,'ffc35b' if i%2 else MOSS,0,17+i*14,3.3,5)
   box(c,K,-201,105,386,54);box(c,Y,-211,111,402,4)
   for i in range(-2,3):ornament(c,73*i,133,.38,t)
 if t>=37.43:
  y=939-307*w
  for j in range(3):
   box(c,'2a2021',-31,y+j*94,1667,99)
   for i in range(18):
    x=i*112-89-51*(j%2)
    box(c,'522824' if i%3 else '341d1c',x,y+j*94+3,109,89)
    stroke(c,BR,(x,y+j*94+3),(x+108,y+j*94+8),4)
  for i in range(16):box(c,D,i*112,y-47,77,49)
  if w:refugees(c,t,y+248,.78,-2142-347*w)
 cinders(c,t,174,1.46)
 inscription(c,'商','鹿台','',1342,141,S(t,34.52,34.94)*(1-S(t,37.7,38.86)))
def ashes(c,t):
 u=S(t,38.87,40.44)
 sky(c,'d69956','f8e3a2','d89b52')
 with at(c,811,419,1+.28*u,.072-.111*u):
  for i in range(-6,7):
   x=i*176
   box(c,'a97039',x,-611,6,1251)
   for j in range(16):stroke(c,'975f2e',(x+9*j,-611),(x+8*j+8*sin(i*67+j),643),1.1,1,.38)
   if i not in (-1,0):
    for j in range(-2,3): 
     with at(c,x+75,173*j,.47):
      glyph(c,j+3*i,1,'aa7542')
  for i in range(2):
   for j,ch in enumerate(('鹿台夜火','一炬成灰')[i]):
    a=S(t,38.91+i*.44+j*.103,39.12+i*.44+j*.103)
    if a:letters(c,ch,93-i*174,-209+j*142+23*(1-a),121,K,0,op=a)
  p=S(t,39.62,40.57)
  with at(c,46+243*p,-77+142*p,1.72,.76):
   box(c,K,-16,-801,32,805)
   for j in range(5):
    box(c,'b78043',-15,5-12*j,31,3)
   poly(c,D,[(-17,1),(24,-8),(28,33,9,64,3,80),(-13,72,-28,46,-17,1)])
   for j in range(11):stroke(c,D,(j*3-18,21),(-2+j*1.7,82+7*sin(j)),2)
  if p:stroke(c,D,(183,184),(183,182+611*p),4,.62)
 flecks(c,t,94,1)

def angler(c,t):
 u=S(t,40.52,42.34);v=S(t,42.14,43.78)
 from origin_zhou import shoal,sandbars
 shoal(c,t,u,v)
 water(c,t,934,544,952)
 sandbars(c,t,u,v)
 for j in range(6):skiff(c,t,192+337*j-327*u,554+37*(j%2),123+31*sin(j*86),False)
 with at(c,497-178*u-215*v,672,1.54-.61*u):
  poly(c,K,[(-467,38),(-114,-26),(184,-23),(226,4),(194,26),(-401,41)])
  poly(c,D,[(-73,-36),(-132,23),(38,4),(51,-73),(-17,-145)])
  oval(c,K,-1,-155,31)
  poly(c,'5a3a24',[(-91,-162),(0,-213),(81,-172)])
  for i in range(-8,9):stroke(c,Y,(0,-211),(i*10,-166-i),3)
  poly(c,W,[(23,-143),(63,-93),(45,-99),(26,-116)])
  line(c,K,19,[(11,-90),(61,-47),(107,-55)])
  line(c,Y,3,[(9,-89),(58,-34),(108,-49)])
  line(c,K,6,[(49,-29),(184,-169,355,-356,558,-295+7*sin(4*t))])
  x=558;y=25+9*sin(4*t)
  line(c,D,1.7,[(x,-295+7*sin(4*t)),(x,y)])
  stroke(c,H,(x,y-17),(x,y+3),4,1)
  for i in range(6):
   q=(t*.56+i*.166)%1
   with at(c,x,y,1,0,.164):arc(c,0,0,1+161*q,0,TAU,W,3.6,1-q)
 birds(c,t,1094-387*u,179,1.6,8,K,-1)
 rushes(c,t,t*135,947,1.63)
 inscription(c,'周','渭水','',1346,148,S(t,40.68,41.21)*(1-S(t,43.21,43.66)))
 if v:
  with at(c,989,1420-641*v,.21+1.22*v):
   stroke(c,K,(0,315),(0,-528),17,1)
   standard(c,t)
def standard(c,t):
 pts=[]
 for j in range(52):
  p=j/51;v=54*p**.77*sin(11*p-6*t)
  pts.append((-587*p,-498+v+29*p))
 poly(c,R,pts+[(x,y+232) for x,y in pts[::-1]])
 for j in (3,13,217,227):line(c,H,2.5,[(x,y+j) for x,y in pts])
 for j,(x,y) in enumerate(pts):
  if j%2==0:stroke(c,'82251c',(x,y+15),(x,y+211),3.9,.18,.56)
 letters(c,'周',-196,-373+16*sin(3.66-6*t),142,GLOW,0,edge=3)

def field(c,t):
 u=S(t,43.58,45.06);v=S(t,45.09,46.7)
 from origin_zhou import reeds
 reeds(c,t,u)
 # Fractured farmland separates its people as the camera climbs.
 with at(c,800,372-208*v,1,-.112*v):
  box(c,grad(0,0,0,754,'996139','54271f','21171b'),-1489,0,3106,823)
  for j in range(-24,25):
   x=j*73
   stroke(c,'c68c45',(x*.25,6),(x,855),6,.71)
  for i in range(14):
   p=((i*.10+u*.45)%1)**2
   y=p*727
   stroke(c,Y,(-1135,y),(1149,y+7),1+7*p,1,.83)
  for k in range(57):
   x=1191*sin(k*138)*(.64+(k/134))
   y=37+531*(k/57)**1.5
   if abs(x)>1010:continue
   q=S(t,43.65+k*.029,44.22+k*.029)
   if not q:continue
   with at(c,x,y,(.16+.83*k/57)*q,.072*sin(k)+sin(k*91)*v*.37):
    if k%5==0:hut(c,0,0,.84,True)
    else:walker(c,0,0,.83,t+k*.63,k)
  if v:
   for j in range(-2,3):
    x=217*j
    crack=[(x,2)]
    for i in range(1,22):
     y=i*41*v
     crack.append((x*(1+y*.001)+sin(i*2.72+j*33)*31+47*cos(j*36+i*.69),y))
    poly(c,'32151a',crack+[(x+v*(24+19*sin(i*41+j)),y-2) for i,(x,y) in enumerate(crack[::-1])])
    line(c,'ffae54',2.5,crack)
 exit=S(t,43.7,44.72)
 with at(c,989+1899*exit,779,1.43+.22*u,-.27*exit):
  stroke(c,K,(0,315),(0,-528),17,1)
  standard(c,t)
 flecks(c,t,117,1)

def maiden(c,t):
 # The anonymous girl at the battlement is seen in a single fire-lit profile.
 autumn=t>51.
 u=S(t,46.63,48.22) if not autumn else 1-S(t,51.34,52.9)
 close=bell(t-47.08,.085) if not autumn else S(t,51.92,52.63)
 from origin_zhou import chamber
 chamber(c,t,u,autumn)
 closeup=(1-S(t,51.46,52.48)) if autumn else S(t,47.71,48.25)
 with at(c,1125-191*u+876*closeup,379+48*u+53*closeup,2.18+.64*u+9.1*closeup,-.099+.07*u):
  for j in range(13):
   with at(c,114,6,-1,0,1):streamer(c,0,7*j-79,243+46*cos(j*53),67,t*.56,K,j*.19,112+34*cos(21*j),'985634')
  # High wrapped collar and sloping shoulder.
  poly(c,'b04c2e',[(-63,16),(41,-39),(108,121),(-53,164)])
  poly(c,'ffcb80',[(-48,36),(18,0),(52,132),(-35,141)])
  poly(c,'741d20',[(-49,84),(24,125),(83,53),(192,76),(294,358),(-115,388)])
  poly(c,'b3311e',[(89,72),(147,86),(205,141),(32,232),(-18,177)])
  line(c,Y,11,[(-56,84),(19,125),(96,60)])
  for i in range(5):ornament(c,89+i*11,106+i*27,.35,t,1)
  with at(c,-17*u,0,1,.26-.43*u):
   oval(c,K,66,-91,111,131)
   for i in range(3):
    x=62+i*39;y=-121+11*i
    oval(c,D,x,y,55,42)
    for j in range(3):arc(c,x,y,45-j*4,-.9,2.41,Y,1.28)
   # Rounded forehead, short turned-up nose and pursed lips.
   p=[(-44,-108),(-96,-121,-130,-61,-112,-43),(-107,-34),(-110,-24),(-132,-7),(-136,0),(-126,5),(-113,8),(-113,14),(-119,18),(-115,25),(-107,28),(-104,39),(-107,57,-94,69,-76,65),(-41,59),(-14,41),(22,8)]
   poly(c,'ffcd81',p);line(c,D,2.2,p)
   poly(c,'ce7040',[(22,0),(-4,-34),(-52,-10),(-76,39),(-104,39),(-89,60),(-50,53)])
   poly(c,'ed9a57',[(-110,-71),(-72,-63),(-63,-30),(-102,-20)])
   poly(c,'ffdfa1',[(-103,-16),(-67,-18),(-41,-8),(-58,18),(-87,23)])
   line(c,'542021',5,[(-99,-49),(-79,-52,-53,-79,-31,-69)])
   # The approaching signal fire is reflected in the long black eye.
   g=1-close
   poly(c,'992a1c',[(-102,-25),(-65,-37-11*g),(-26,-56),(-62,-22)])
   poly(c,D,[(-102,-24),(-74,-31-7*g),(-26,-45-8*g),(-58,-25),(-82,-21)])
   if g>.023:
    oval(c,'fff0bd',-76,-24,18,6*g);oval(c,D,-83+5*(1-u),-24,7,7*g)
    oval(c,Y,-86,-27,2.2,2.2*g)
    if closeup>.05:
     with at(c,-82,-20,.032*closeup,0,.037*closeup*g):
      flame(c,0,0,1,t)
      halo(c,0,-83,135,Y,.43)
   stroke(c,R,(-52,-16),(-37,-21),2)
   stroke(c,'aa3821',(-113,0),(-120,3),1.8)
   poly(c,'9e201e',[(-119,16),(-110,13),(-87,19-4*u),(-106,28),(-116,24)])
   stroke(c,W,(-116,18),(-95,18),1.2)
   poly(c,K,[(-111,-77),(-70,-168,58,-175,123,-89),(57,115),(11,69),(-8,-9),(13,-58),(-55,-76),(-93,-63)])
   for i in range(8):line(c,'9c6033',1.1,[(-118+5*i,-87),(-66,-121-i*5,23,-86-i*7,88,-77-i*4)])
   oval(c,H,1,0,16,24);oval(c,'ce7849',5,1,11,17)
   stroke(c,H,(-61,-95),(178,-84),4,1)
   for i in range(7):
    with at(c,65,-91,1,TAU*i/7):
     oval(c,Y,0,-18,8,16)
     oval(c,R,0,-19,5,11)
   oval(c,W,65,-91,7)
   import filigree
   with at(c,-3,22,1,.16*sin(5*t+.1)+.32*u-.18):
    line(c,Y,2,[(0,0),(0,59)]);oval(c,Y,0,0,6)
    oval(c,JADE,0,33,8,16);oval(c,H,0,54,4,7)
   filigree.amber(c,t,u)
   for j in range(8):
    x=75+j*9
    with at(c,x,-62,1,.17*sin(t*4+j*.18)+.25*u-.11):
     stroke(c,Y,(0,0),(0,121-11*j),1.4,1)
     for i in range(11-j):oval(c,Y,0,11*i,2,3)
     oval(c,R,0,121-11*j,4,7)
 cinders(c,t,92)
def watch(c,x,y,s,t,k,intensity):
 with at(c,x,y,s):
  poly(c,'251d1d',[(-92,16),(-67,-132),(68,-132),(96,10)])
  poly(c,'94422b',[(-92,16),(-67,-132),(-19,-120),(-23,16)])
  for i in range(6):
   stroke(c,'b9552c',(-76,-101+i*16),(69,-105+i*16),1.7)
  box(c,D,-86,-142,161,36);box(c,Y,-87,-136,162,3)
  for j in range(6):box(c,K,j*28-83,-157,21,21)
  if intensity>.001:
   halo(c,-4,-213,251,Y,intensity*.57)
   for i in (-1,0,1):flame(c,i*29,-148,intensity*(.62+.17*cos(i*64)),t+i,k)
def beacons(c,t):
 u=S(t,48.24,49.82);v=S(t,49.66,51.34)
 from origin_zhou import distant
 distant(c,t,u,v)
 for j in range(10):
  x=1119-91*j-16*j*j+v*j*j*6.2
  y=361+j*51
  scale=.14+j*.012+j*j*.013
  pts=[(-31,y+91),(x-187*scale,y+98*scale),(x-66*scale,y-3),(x+76*scale,y),(x+437*scale,y+116*scale),(1660,y+271),(1791,986),(-125,999)]
  poly(c,blend('1d414b','070f1a',.2+j*.088),pts)
  line(c,'a67846',2,pts[:5])
  for k in range(24):
   stroke(c,'29545a',(x+73*scale+5*k*scale,y+k*3*scale),(x+312*scale+17*k*scale,y+165*scale),1.7)
  intensity=S(t,48.22+(9-j)*.15,48.51+(9-j)*.15)
  halo(c,x,y-158*scale,205*scale,'ff8a21',.57*intensity)
  watch(c,x,y,scale,t,j,intensity)
 with at(c,1224+376*(1-v),903,.93+.88*v):
  watch(c,14,33,1.32,t,25,S(t,49.74,50.25))
 cinders(c,t,144)
 inscription(c,'西周','烽火','',227,156,S(t,48.25,48.64)*(1-S(t,50.68,51.21)))

def ascension(c,t):
 if t<34.41:villages(c,t)
 elif t<38.92:citadel(c,t)
 elif t<40.55:ashes(c,t)
 elif t<43.59:angler(c,t)
 elif t<46.66:field(c,t)
 elif t<48.25 or t>=51.37:maiden(c,t)
 else:
  from origin_travel import fly
  fly(c,t,watch)
 if t>52.54:
  u=S(t,52.54,52.96)
  for k in (-1,1):
   pts=[(800+k*(974*(1-u)+41*sin(i*61)),i*58-55) for i in range(19)]
   poly(c,INK,pts+[(800+k*1240,989),(800+k*1240,-100)])
   line(c,Y,6,pts)
   for j in range(3):line(c,'874324',4,[(x+k*18*j,y) for x,y in pts],.92)
