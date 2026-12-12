"""The two northern passes. One mountain wall, two different horizons."""
from ink import *
from writing import letters,stamp,inscription
from mountains import sun,peaks,sky,horizon
from palace import hall,tower
import crosswind as cam
from refrain import glint
from scipy.ndimage import gaussian_filter
from terrain_data import mercator
from atlas import nimbus,glowingline
TM=(115.612,40.379);JU=(116.069,40.287);BJ=(116.398,39.914);SH=(119.756,40.012)
def coords(point):return np.array(mercator(*point))+np.array([-512,1280])
@lru_cache(1)
def board():
 f=TMP/'yanshan.npy'
 if f.exists():rgba=np.load(f)
 else:
  z=np.load(BASE/'north.npz')['metres'].astype('f4')
  a=gaussian_filter(z,.65);dy,dx=np.gradient(a)
  hills=np.clip(np.hypot(dx,dy)/26,0,1)
  high=np.tanh(np.maximum(a,0)/1200)
  t=.23+high*.18+.48*np.tanh((dx*.9+dy*.83)/35)*hills
  t+=np.sin(a/64)*hills*.046
  rgb=np.stack([np.interp(t,[-.1,.2,.282,.45,.66,.94],v) for v in [[6,16,46,105,178,254],[23,54,83,102,137,209],[33,60,71,74,76,139]]],2)
  wet=z<=0
  rgb[wet]=(np.array([19,72,82])[None,:]*(.97-.36*np.tanh(-z[wet]/33)[:,None]))
  rgb*=1+np.random.default_rng(73).normal(size=a.shape)[:,:,None]*.052
  rgba=np.empty((*a.shape,4),'u1');rgba[:,:,:3]=np.clip(rgb[:,:,::-1],0,255);rgba[:,:,3]=255
  np.save(f,rgba)
 return cairo.ImageSurface.create_for_data(rgba,cairo.FORMAT_ARGB32,2048,1536)
def relief(c,t,east):
 u=t-(223.22 if east else 210.88)
 centre=coords((118.12,40.06) if east else (116,40.19))
 home=BJ if east else TM;dest=SH if east else BJ
 a=S(u,0,.71);b=S(u,2.29,3.12)
 zoom=(1.66 if east else 4.47)*(1+.46*(1-a)+1.72*b*b)
 centre=centre+(coords(home)-centre)*.79*(1-a)+(coords(dest)-centre)*.84*b
 loc=lambda p:np.array([800,423])+(coords(p)-centre)*zoom
 with at(c,800,423,zoom):
  c.translate(*(-centre));c.set_source_surface(board());c.paint()
 if east:
  pts=[BJ,(116.51,39.97),(116.932,39.97),(117.41,40.04),(117.76,40.03),(118.16,39.81),(118.73,39.75),(119.11,39.79),(119.55,39.93),SH]
 else:pts=[TM,(115.78,40.36),(115.94,40.36),(116.01,40.36),JU,(116.21,40.23),(116.29,40.11),BJ]
 for j in range(len(pts)-1):
  line(c,'d7a85d',2.3,[loc(pts[j]),loc(pts[j+1])],.75)
 draw=S(u,.26,2.07)*(len(pts)-1)
 ix=min(len(pts)-2,int(draw))
 px=vec(loc(pts[ix]),loc(pts[ix+1]),draw-ix)
 glowingline(c,np.array([loc(p) for p in pts[:ix+1]]+[px]),6)
 nimbus(c,*px,93,.8,True)
 for j in range(29):
  x,y=px
  oval(c,W,x-7*j+20*cos(37*j+u*3),y-23*sin(71*j+8*u),1.13+j%4,a=.77*(1-j/29))
 glint(c,*px,27+98*bell(u-2.05,.19))
 shown=1-S(u,2.26,2.71)
 if east:
  labels=[(BJ,'京师',15,-84),(SH,'山海关',-21,-81)]
  letters(c,'燕  山',772,181,55,'f5cd8b',2,op=.94*shown,edge=6,angle=.19)
  for i in range(63):
   x=929+((i*131+29*t)%725);y=480+.49*(1626-x)+127*sin(89*i)
   if y<546-.29*(x-1370):continue
   stroke(c,'7cbaae',(x,y),(x+13+27*sin(i),y-2),2.,0,.54*shown)
  letters(c,'渤  海',1106,655,61,'cef3d4',2,op=.94*shown,edge=6,angle=-.09)
 else:
  labels=[(TM,'土木堡',-13,-78),(JU,'居庸关',78,-65),(BJ,'京师',112,14)]
 for v,name,xx,yy in labels:
  x,y=loc(v)
  vis=shown*S(x,98,179)*(1-S(x,1421,1544))*S(y,105,181)*(1-S(y,688,795))
  nimbus(c,x,y,71,.72*vis,True)
  for d in (0,1):
   r=15+((u*1.2+d*.5)%1)*44
   c.arc(x,y,r,0,TAU);tint(c,W,vis*(1-r/61));c.set_line_width(2.2);c.stroke()
  oval(c,'8b241a',x,y,16,a=vis);oval(c,Y,x,y,10,a=vis)
  nimbus(c,x+xx,y+yy,129,.81*vis)
  letters(c,name,x+xx,y+yy,65,'ffe4a4',0,op=vis,edge=5.5)
 inscription(c,'明','甲申' if east else '京畿', '1644' if east else '1449',165 if not east else 1424,485 if not east else 135,shown*S(u,.19,.65))
 if not east and u>2.4:
  for i in range(58):
   p=(u-2.4)*1.51;xx=i*29
   yy=1137-1180*p+168*sin(i*51)
   poly(c,K,[(xx-100,1100),(xx,yy),(xx+54,yy-67),(xx+102,996)],min(1,p*1.4))
@lru_cache(2)
def rampart():
 f=cairo.ImageSurface(cairo.FORMAT_ARGB32,2500,1080);d=cairo.Context(f);d.scale(1.2,1.2)
 box(d,'11272e',0,474,2170,446)
 for j in range(26):
  box(d,'10252d',90*j,437,58,74)
  box(d,'dca45f',90*j,436,58,7)
 for j in range(15):
  for i in range(29):
   box(d,'435051' if (7*i+j)%5 else '323e41',-107+91*i+(j%2)*45,508+j*32,89,30,.52)
 # Cut-stone gate seen obliquely through the snow. The wall line recedes westward.
 with at(d,1112,454):
  poly(d,'162930',[(171,-271),(418,-233),(451,488),(189,488)])
  for j in range(14):
   line(d,'627375',2,[(187,-230+j*41),(408+j*2,-206+j*39)],.69)
  for j in range(3):
   for k in range(4):
    x=226+k*48;y=-216+k*7+j*65
    box(d,'07181e',x,y,17,31);box(d,'ad9f6f',x,y+31,17,2)
  poly(d,'243c43',[(-354,507),(-298,-257),(197,-273),(244,505)])
  for j in range(19):
   w=j*2+254
   with at(d,-47,-243+41*j,1,-.032):
    line(d,'586665',2,[(-w,0),(w,0)])
    for i in range(-2,3):
     x=i*92+j%2*44
     stroke(d,'465551',(x,0),(x,41),2,1)
  for j in range(3):
   for k in range(8):
    x=-271+k*58;y=-231-1.85*k+j*69
    box(d,'0d1c20',x,y,29,43)
    box(d,'081319',x+5,y,24,39)
    if (k*2+j)%5==1:box(d,'ec914b',x+5,y+13,18,24)
    box(d,'b6c5b9',x-3,y+40,35,4)
  for k in (-1,1):
   with at(d,-38,0,k,0,1):
    poly(d,'17282d',[(216,487),(194,-69),(247,-57),(293,493)])
    line(d,'748681',4,[(195,-61),(227,485)])
  poly(d,'19282c',[(-346,-252),(-257,-348),(163,-360),(367,-317),(457,-223),(193,-243)])
  for i in range(30):
   x=i/29
   stroke(d,'577372',(-265+425*x,-345-x*11),(-343+547*x,-259-x*17),4,1)
  poly(d,'c9dbce',[(-369,-275),(-164,-260,109,-277,213,-292),(331,-259),(457,-243),(454,-233),(202,-281),(-352,-256)])
  line(d,'d7c899',7,[(-264,-348),(166,-362),(365,-319)])
  for i in range(3):
   poly(d,('52615e','121f23','080f16')[i],[(-187+16*i,525),(-187+16*i,246),(-187+16*i,40+22*i,103-16*i,40+22*i,103-16*i,246),(103-16*i,525)])
  line(d,'c88c4d',6,[(-170,511),(-170,243),(-170,82,89,82,89,244),(89,511)])
  box(d,'122025',-315,-23,537,49);box(d,'a6623a',-315,-23,537,6)
  for i in range(10):
   x=-308+i*54
   box(d,'14262c',x,-48,37,51);box(d,'d9e6d8',x,-48,37,6)
  line(d,'e0c48d',2,[(-133,63),(48,63)])
 return f
def guard(c,t,x,y,z):
 # A fictional runner on the parapet. Broad quilted mantle and tied winter hood.
 with at(c,x,y,z,-.036*sin(t*4)):
  poly(c,'111c22',[(-369,218),(-247,-114),(-127,-211),(-91,-246),(14,-234),(82,-191),(163,-88),(214,209)])
  poly(c,'364f51',[(-269,213),(-265,-62),(-184,-161),(33,-171),(19,211)])
  for i in range(8):
   h=-101+i*41
   for j in range(6):
    xx=j*38-197
    stroke(c,'bd8045',(xx,h),(xx+4,h+32),2)
    oval(c,Y,xx+5,h+3,2.2)
  with at(c,0,-244,1,-.145+.16*sin(3*t)):
   poly(c,'ca6937',[(-51,-85),(62,-48),(59,-26),(74,-6),(63,0),(65,17),(42,55),(-48,21)])
   poly(c,'ffbc63',[(16,-51),(55,-43),(57,-31),(35,-27),(55,-18),(44,4),(64,17),(32,13)])
   stroke(c,K,(12,-34),(56,-29),6)
   stroke(c,W,(32,-24),(54,-27),3)
   poly(c,'141d24',[(62,18),(41,13),(-7,-11),(12,46),(45,75),(59,43)])
   poly(c,'121923',[(-101,27),(-80,-104),(-19,-134),(39,-114),(84,-48),(3,-45),(-24,48),(-119,107)])
   poly(c,'356366',[(-109,44),(-72,-93),(-31,-117),(28,-104),(60,-56),(-51,-44)])
   line(c,Y,4,[(-86,-45),(52,-59),(85,-48)])
   for j in range(4):line(c,Y,1.7,[(-43+j*13,-108),(-69+j*18,-51)])
   oval(c,Y,-57,-20,10);oval(c,'74472c',-57,-20,6)
   import filigree
   filigree.trim(c,t)
  line(c,'84251b',34,[(-154,-178),(39,-168),(92,-198)])
  cam.staff(c,t)
  line(c,'161f29',68,[(30,-78),(81,21),(191,-63)])
  line(c,'4a5c51',43,[(46,-86),(92,-8),(175,-56)])
  for j in range(4):line(c,'f4a15e',9,[(179,-48-j*10),(204,-44-j*11)])
def snowgate(c,t):
 u=t-213.92;q=S(u,.31,2.8)
 sky(c,'0e242e','93afb0','c9d1b6')
 for i in range(3):
  clouds(c,t,173*u+i*113,84+138*i,1.78,('11232c','2e494d','a3b2a7')[i],.54,72+i)
 for j in range(16):
  x=j*153-214-65*u; y=399+78*cos(j*891)
  poly(c,'496367',[(x-163,673),(x-40,y+26),(x,y),(x+66,y+31),(x+101,724)])
  line(c,'c3cdc0',5,[(x-40,y+26),(x,y),(x+66,y+31)])
 a=S(u,0,1.49)
 z=.49+.39*a+.52*S(u,1.58,3.2)
 with at(c,1133-254*a+527*S(u,1.55,3.2),393+185*a+59*q,z):
  c.set_source_surface(rampart(),-1285,-479);c.paint()
 cam.approach(c,u)
 p=S(u,.35,1.81);near=S(u,1.52,3.24)
 guard(c,t,-515+860*p+193*near,778-90*p+442*near,1.14+.17*p+1.86*near)
 for k in range(3):
  x=2517-2430*u+1261*k
  if x<-356 or x>1700:continue
  box(c,'0b1f24',x,726-65*cos(k),364,330)
  box(c,'91b0a3',x,723-65*cos(k),365,10)
 inscription(c,'明','京师','',1450,126,S(u,.16,.66)*(1-S(u,2.69,3.11)))
 for j in range(434):
  d=(j%53)/53
  p=(u*.65+d*1.1+j*41.9)%1;y=p*(1220+56*d)-134
  xx=(18*j*17+563*p+184*sin(p*2+j*176))%2050-215
  stroke(c,W,(xx,y),(xx-19*d+7*cos(j),y-12-8*sin(j)),2.3+7*d*d,.21,(.29+.68*d)*S(u,.15,1.16))
 box(c,'bedbd1',0,0,1600,900,.45*bell(u-3.198,.17))
@lru_cache(2)
def courtyard(lit=False):
 from last_lamp import panes
 f=cairo.ImageSurface(cairo.FORMAT_ARGB32,2240,1130);c=cairo.Context(f)
 c.translate(1120,0)
 for j in range(9):
  z=.11+j*.05;y=239+31*j+4.11*j*j
  for k in range(-10,11):
   if k==0 or abs(k*519*z)>1200:continue
   hall(c,519*z*k,y+16*cos(k*j),z*.74,False)
   if lit:panes(c,519*z*k,y+16*cos(k*j),z*.74)
  box(c,'432127',-1381,y+8,2781,54+12*j)
  for k in range(8):stroke(c,'cd8151',(-1163,y+8+k*10),(1136,y+8+k*10),.83,1,.44)
  if j%2==0:
   hall(c,0,y+16,z*1.5,not lit)
   if lit:panes(c,0,y+16,z*1.5)
  if j<7 and not lit:
   mist=cairo.LinearGradient(0,154,0,y+62)
   mist.add_color_stop_rgba(0,.48,.18,.11,0);mist.add_color_stop_rgba(.5,.72,.24,.115,.127)
   mist.add_color_stop_rgba(1,.92,.52,.17,.28)
   box(c,mist,-1200,145,2400,y-64)
 return f
def wintertree(c,t):
 def bough(x,y,L,angle,w,j):
  k=x+L*cos(angle);r=y+L*sin(angle)
  line(c,D,w,[(x,y),(.52*x+.48*k+16,.48*y+.52*r),(k,r)])
  stroke(c,'ab7752',(x-5,y),(k-8,r),max(1,w*.061))
  if j:
   bough(k,r,L*.75,angle+.59*cos(j*33)+.44,w*.58,j-1)
   bough(k,r,L*.81,angle-.52+.29*sin(7*j),w*.56,j-1)
  elif sin(17*x)>.1:
   oval(c,'aa3220',k,r,8,3)
 bough(1451,918,437,-1.63,165,6)
 bough(1405,658,346,-2.51,77,5)
 bough(1419,379,347,-2.77,52,6)
def city(c,t):
 u=t-217.13;v=S(u,.09,4.68);r=S(u,3.62,5.98)
 from last_lamp import lamplight,fall
 sky(c,'401927','d97537','ffcd64');sun(c,755,185+150*v+128*S(t,221,221.94),230+119*r,False,t)
 if t>219.85:
  c.push_group()
  sun(c,755,185+150*v+128*S(t,221,221.94),230+119*r,True,t)
  c.pop_group_to_source();c.paint_with_alpha(S(t,219.85,221.39))
 peaks(c,287,72*v,185,('673636','a44827','e8af52'),61)
 clouds(c,t,-211*u,163,.88,'733224',.64)
 with at(c,784+303*sin(v*pi)-88*v,171*v-566*(1-v),1.69-.90*v,-.204*(1-v)):
  c.translate(-1120,0);c.set_source_surface(courtyard());c.paint()
  if t>218.84:lamplight(c,t,courtyard(True))
 if t>219.15:
  q=S(t,219.15,220.41);r=S(t,221.64,222.42)
  box(c,'0a1320',0,0,1600,900,.19*q+.71*r)
 for j in range(3):
  birds(c,1.42*t,1319-u*139+301*j,125+48*j+24*sin(u+j),.64+.125*j,8)
 box(c,grad(0,647,0,914,'713521','0f171a'),0,697+32*v,1600,359)
 for j in range(8):
  y=712+29*v+23*j;stroke(c,'ad7745',(-30,y),(1654,y),2,.71)
 with at(c,719+336*sin(v*pi*1.3),734+26*v,3.89-3.31*S(u,0,3.62)):
  # Only the abandoned robe remains as the courtyard recedes.
  line(c,'972519',10,[(-121,-12),(-58,-31),(44,-13),(124,-8)])
  poly(c,'a63219',[(-156,3),(-91,-32),(-51,-37),(8,-71),(124,-4),(196,8)])
  line(c,Y,4,[(-143,-4),(-53,-28),(46,-9),(179,8)])
  with at(c,0,-57,1,-.19):
   poly(c,K,[(-40,-53),(36,-53),(43,0),(-41,0)])
   box(c,D,-103,-61,193,13)
   line(c,Y,3,[(-103,-60),(92,-60)])
   for k in range(10):
    x=k*13-38
    stroke(c,Y,(x,-48),(x+5*sin(t*3),-18+11*cos(k)),1.8,.65)
    oval(c,W,x+5*sin(t*3),-18+11*cos(k),2.1)
 if u>1:
  with at(c,1364*(1-S(u,1,4.86)),10):wintertree(c,t)
 cam.cliffs(c,t,u)
 inscription(c,'明','煤山','1644',212,217,S(u,.63,1.34)*(1-S(u,5.36,6.04)))
 flecks(c,t,140)
 for j in range(38):
  x=(j*367-t*297)%1881-96;y=1080*((j*.88+u*.33)%1)-68
  with at(c,x,y,.7+.5*cos(31*j),t*3.14+22*j):
   poly(c,R,[(-35,0),(0,-16),(11,0),(0,9)])
 city_on_map=np.array([800.,423.])+(coords(BJ)-coords((118.12,40.06)))*1.66*1.46*.21
 fall(c,t,city_on_map,relief)
def game(c,t):
 u=t-226.31;a=S(u,0,1.53)
 sky(c,'412120','f5ca74','674732')
 project=cam.turn(c,u,t)
 for j in range(27,-20,-1):
  p=[project(-29,j),project(29,j),project(29,j-1),project(-29,j-1)]
  poly(c,'9f582b' if j%2 else 'b96e35',p);line(c,'492224',2.7,p[:2])
 for i in range(-27,28):line(c,'552b20',2.8,[project(i,28),project(i,-20)])
 for i in range(92):
  a1=1321*sin(70*i);y=(i*173-t*37)%925
  stroke(c,'fbd576',(800+a1,y),(976+a1,y-14),.87,0,.42)
 for j in range(15,-16,-1):
  for i in range(-15,16):
   k=sin(i*833+j*137+i*j*6.78)
   if k<.37 or (abs(i)<3 and -8<j<-1):continue
   x,y=project(i,j);r=(project(i+1,j)[0]-x)*.448
   if y>1043 or x<-145 or x>1711:continue
   stone(c,x,y,r,cos(i*24+j*8)>0)
 v=lin(u,.82,1.69)
 x,y=project(0,-5)
 if u>.71:
  if u<=1.7:stone(c,x,y-967*(1-v*v),65,False)
  if u>1.7:
   with at(c,x,y,1+12*S(u,2.21,3.06)):
    stone(c,0,0,71,False)
def stone(c,x,y,r,light):
 oval(c,'331e1a',x+5,y+r*.28,r*1.12,r*.67,.66)
 oval(c,'663a25' if light else '0c161c',x,y,r,.77*r)
 oval(c,grad(0,y-r,0,y+r,'ffedb4' if light else '428188','deb063' if light else '09161a'),x,y-r*.2,r,.7*r)
 oval(c,'ffffdb',x-r*.42,y-.47*r,r*.21,r*.075,.55)
def episode(c,t):
 if t<213.92:relief(c,t,False)
 elif t<217.13:snowgate(c,t)
 elif t<223.22:city(c,t)
 elif t<226.31:relief(c,t,True)
 else:game(c,t)
