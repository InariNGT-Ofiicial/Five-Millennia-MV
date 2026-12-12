"""Tang and Song. All portraits are fictional bystanders, messengers and travellers."""
from capital_city import *
from capital_camera import corolla,chrysanthemum_sea,close_petal
from capital_song import interior,bridge,shallows,marsh_edge
from capital_lanes import alley,rubble
from capital_gallery import gallery,causeway,guard
from capital_roles import envoy as exile,passer,procession
from writing import inscription
from verses import redcut
from refrain import glint

# Different buildings, lighting and sightlines for each of the four cities.

def door(c,x,s,t):
 # Carved vermilion leaves and bronze rings.
 with at(c,x,0,s,0,1):
  box(c,grad(0,0,820,0,'932613','601a15','241a19'),0,-45,936,1030)
  for j in range(13):
   box(c,'48211b',71*j,-5,4,936)
   stroke(c,'ca5328',(71*j+3,0),(71*j+3,942),2.1,.59)
  for i in range(8):
   for j in range(9):
    xx=43+94*i; yy=43+103*j
    oval(c,'4c1f18',xx+5,yy+6,15)
    oval(c,'b76f35',xx,yy,13);oval(c,'f8c56e',xx-3,yy-3,9.5)
  for y in (0,362,835):
   box(c,'1b292a',0,y-15,920,31);box(c,'b17835',0,y-15,920,2)
  box(c,D,0,-9,23,966);box(c,'e59a4c',0,-9,5,966)
  with at(c,144,414,1):
   for i in range(12):
    with at(c,0,0,1,i*TAU/12):poly(c,'c8813b',[(-36,0),(0,-125),(36,0)])
   for r,col in ((93,Y),(86,D),(80,'a56330'),(65,'392826'),(51,'ae6931')):oval(c,col,0,0,r)
   for k in (-1,1):
    poly(c,Y,[(k*11,-7),(k*62,-42),(k*39,-9),(k*58,26)])
    oval(c,Y,k*30,-12,8)
   with at(c,0,40,1,.12*sin(t*4)):
    for r,w,col in ((55,19,K),(55,13,'b67d45'),(51,4,W)):
     c.arc(0,53,r,0,TAU);tint(c,col);c.set_line_width(w);c.stroke()
   oval(c,Y,0,27,17)
  stroke(c,'f4bf6d',(2,156),(3,620),10,.27)

def gate(c,t):
 move=S(t,134.96,136.48);open_=S(t,137.77,139.89)
 dash=S(t,138.49,139.68)
 track=14*open_+S(t,139.72,141.17)*175-89*sin(pi*dash)
 progress=.34*open_+.62*dash+.35*S(t,139.68,141.17)
 with at(c,800+.64*track,437+54*dash,1+.24*progress,.081*sin(pi*dash)):
  c.translate(-800,-432)
  gallery(c,t,progress)
  for side in (-1,1):
   for j in range(8):
    # Pass two echelons in the hall before meeting the official.
    a=(j+2.15*progress)/7
    k=.24+.59*a**2.81
    exile(c,800+side*526*k,517+302*k,.65*t,k)
 for k in (-1,1):
  with at(c,800+241*(1-move)-77*sin(pi*move)-114*sin(pi*open_),413+114*(1-move),
          1.41+.18*move+.72*sin(pi*open_),-.08*(1-move)+.045*sin(pi*open_)):
   c.transform(cairo.Matrix(1,.2*k*open_,0,1,0,0))
   c.translate(0,-413)
   door(c,k*(11+9*move+895*open_**1.5),k*(1-.65*open_),t)
 # Two shadows converge on the doors before they open.
 dark=S(t,136.17,136.72)*(1-S(t,137.77,138.22))
 if dark>.01:
  for k in (-1,1):
   # Keep both headdresses clear of the brass bosses as the leaves swing.
   with at(c,800+k*(721-157*move+934*open_),957,2.13*k,-.054*k,3.15):
    c.push_group();exile(c,0,0,t,1);shadow=c.pop_group()
    tint(c,K,dark*.78);c.mask(shadow)
 if t<139.1:
  inscription(c,'唐','玄武门','626',141,72,S(t,134.96,135.5)*(1-S(t,137.6,138.3)))
 if t>138.12:
  u=S(t,138.66,140.63)
  if t>138.82:
   exile(c,800+track,637+198*u,t,.36+1.51*u)
  flecks(c,t,91,0)

def stone(c,t):
 # A court embroiderer looks up. Her pendant's arc carries into the blank stone.
 u=S(t,141.17,143.89);v=S(t,143.71,144.61);w=S(t,144.22,147.4)
 if v<1:gallery(c,t,u+5*v,True)
 if v>0:
  edge=1600-1670*v
  c.save();c.rectangle(edge,0,1710,904);c.clip()
  causeway(c,t,w)
  exile(c,357+165*w,746-51*w,t,.76-.23*w)
  c.restore()
  if v<1:box(c,'241b19',edge-19,0,42,909)
 if v<1:
  z=1.92+.67*u
  watcher(c,522+174*u-1490*v,413+73*u,z,t,.131-.36*u,bell(t-142.15,.094),True)
  for i in range(3):
   xx=1277+130*i-1723*v;y=23+sin(2*t+i)*17
   line(c,Y,2,[(xx,-16),(xx,y+257)])
   for j in range(9):oval(c,Y,xx,y+38+j*25,6)
   xy=xx+11*sin(4*t+i)
   oval(c,Y,xx,y+260,14)
   for j in range(7):stroke(c,R,(xx,y+266),(xy-22+j*7,y+439+7*sin(t+j)),7,.6)
 if v>0:
  with at(c,2079-1147*v-209*w,699+64*w,1.56-.65*w):
   box(c,'263535',-223,0,461,65);box(c,K,-259,65,536,28)
   poly(c,D,[(-149,2),(-149,-552),(-131,-591,-57,-645,0,-640),(144,-599),(151,0)])
   poly(c,'40544a',[(-122,2),(-122,-551),(-106,-592,-56,-620,-5,-617),(121,-563),(124,0)])
   poly(c,'a69262',[(124,-552),(151,-532),(154,0),(124,0)])
   box(c,grad(-121,-547,119,0,'415b53','283e3a','182c2b'),-118,-526,237,512)
   for i in range(2):line(c,Y,2-i,[(-107+i*8,-14),(-107+i*8,-514+i*8),(107-i*8,-514+i*8),(107-i*8,-14)],.5)
   for side in (-1,1):
    with at(c,0,-546,side,0,1):
     for i in range(5):
      x=15+i*24
      y=-14-22*sin(pi*(i+.5)/5)
      line(c,'192d2d',9,[(x-27,-2),(x-57,y-40,x+53,y-31,x+17,-8),(x+8,11,x-7,3,x-6,-8)])
      stroke(c,'9a8b5f',(x-27,y-17),(x+8,y-19),3)
   for j in range(15):stroke(c,'c4ae71',(-242,66+2*j),(-46+59*cos(j*73),65+2*j),1.23)
   for j in range(39):
    x=-99+183*(j*29.6%1);y=-45-405*(j*43.787%1)
    stroke(c,Y,(x,y),(x-12,y-3),.84,0,.17)
  c.save();c.rectangle(edge,0,1710,904);c.clip()
  guard(c,63-1176*S(t,144.53,145.95),1010,3.82,1,True)
  c.restore()
  inscription(c,'唐','乾陵','',1370,168,S(v,.72,1))
  for k in range(3):pine_branch(c,t,1707+127*k+535*(1-v)-445*w,749-116*w,k)
 flecks(c,t,72,1)

def pine_branch(c,t,x,y,i):
 line(c,D,13,[(x,y+158),(x-7,y-102,x+63,y-193,x-31,y-331)])
 for j in range(12):
  yy=y-277+j*21;b=66+27*sin(j*4+i)
  stroke(c,K,(x,yy),(x+b,yy-61),7)
  stroke(c,K,(x,yy),(x-b,yy-39),7)
  for k in range(9):
   x0=x+b*cos(k*14+j)+3*sin(t+k)
   poly(c,K,[(x0-20,yy-34),(x0+4,yy-77),(x0+33,yy-33)])

def youth(c,t,x,y,z,tilt):
 # A child with twin buns and a wood-and-paper windmill.
 with at(c,x,y,z):
  with at(c,0,0,1,tilt):
   oval(c,K,-6,-29,83,92)
   oval(c,K,-24,-109,29);oval(c,K,-77,-73,30)
   oval(c,R,-58,-71,10,6)
   poly(c,'ee974f',[(-27,4),(-10,-64),(64,-68),(77,-29),(94,-8),(85,0),(83,30),(60,53),(1,41)])
   poly(c,'ffd78a',[(8,-41),(59,-61),(75,-34),(77,-12),(91,-8),(81,1),(73,34),(53,39),(26,23)])
   poly(c,D,[(-61,-72),(-19,-111),(49,-89),(77,-58),(61,-39),(57,-57),(43,-37),(38,-50),(1,-18),(-11,13),(-44,-7)])
   oval(c,'edac5d',-6,4,13,18);oval(c,'c86b33',-9,3,6,8)
   oval(c,'ffeed1',54,-15,10,8);oval(c,K,58,-16,7,8);oval(c,W,61,-19,2)
   stroke(c,D,(42,-32),(63,-29),6,.4)
   oval(c,'e86f38',42,10,13,7);oval(c,'872b17',77,16,8,3+5*abs(sin(8*t)))
  poly(c,'982a19',[(-47,34),(32,31),(76,109),(115,273),(-117,280),(-79,59)])
  poly(c,'d34e22',[(-46,46),(42,55),(63,161),(94,214),(-73,214)])
  line(c,Y,7,[(-36,36),(24,78),(48,47)])
  for j in range(4):stroke(c,'faab51',(-43+j*7,61),(-68+j*10,241),2.1)
  for i in range(6):oval(c,'fcc562',-11,96+i*18,2.4)
  stroke(c,K,(-83,183),(79,166),23,.87)
  # The handle, grasp and pin move together; even the inner blade's full
  # swept circle stays outside the tilted silhouette of the child's nose.
  with at(c,194,92,1,.11*sin(t*3)):
   stroke(c,K,(-5,59),(0,-152),7,1)
   oval(c,'eea658',1,12,19,14)
   for j in range(3):stroke(c,'ac672d',(9,8+j*5),(22,6+j*5),1.6)
   poly(c,R,[(-156,-30),(-121,-2),(-12,-8),(-5,30),(-107,86),(-143,78)])
   poly(c,'a92817',[(-111,54),(-15,17),(-5,30),(-107,86),(-143,78)])
   line(c,Y,5,[(-31,-4),(-17,34)])
   line(c,'f5a14a',2,[(-116,8),(-42,5),(-35,38)])
   with at(c,0,-133,.74,5*t):
    for i in range(5):
     with at(c,0,0,1,i*TAU/5):
      poly(c,'ffb633',[(0,0),(-27,-58),(23,-92),(22,-29)])
      poly(c,R,[(0,0),(-27,-58),(12,-80)])
    oval(c,W,0,0,8)

def street(c,t):
 u=S(t,147.42,149.2);p=S(t,149.38,151.06);v=S(t,152.24,154.64)
 with at(c,737+94*u-196*p+173*v,489-117*p+91*v,1.22+.18*v,.061*sin(pi*u)-.092*sin(pi*p)):
  c.translate(-800,-450)
  alley(c,t)
  procession(c,t-146.8,653,473-452*p)
 box(c,D,0,0,1600,900,.31*u)
 if t<150.89:
  passer(c,t,1102-531*u-1412*p,841,2.06+1.55*u,2)
  inscription(c,'唐','安史','',1391,214,(1-p)*u)
 if p>0:
  halo(c,1162,491,726,'df7836',.36)
  closer=S(t,150.53,152.23)
  youth(c,t,2374-1888*p+118*closer-1314*v,550-140*closer,1.7+.68*closer,.19-.45*S(t,150.9,152.7))
 if 149.25<t<150.97:
  beam=1993-2631*S(t,149.26,150.86)
  with at(c,beam,440,1,-.2):
   box(c,'0b181c',-63,-610,156,1194)
   stroke(c,'9e4826',(72,-598),(81,559),18,.17)
   for j in range(9):stroke(c,'3e3130',(-53+j*14,-334),(j*15-68,345),6,.2)
   line(c,'171e20',73,[(-27,-163),(243,-456)])
 flecks(c,t,113,1)
 if t>151.7:
  w=S(t,151.7,155.25)
  x=939-144*w;y=544-146*w
  halo(c,x,y,316*w+7,'e68d3a',w)
  box(c,D,0,0,1600,900,.61*w)
  flowerstem(c,t,x,y,1+143*w,.061*w)

def flowerstem(c,t,x,y,r,u):
 a=.086*sin(t*2)
 h=961-y
 line(c,'456f4c',16,[(x-48,970),(x+94,y+h*.6,x-113,y+117,x,y)])
 line(c,'d5c470',3,[(x-43,970),(x+96,y+h*.6,x-107,y+117,x+4,y)])
 for i in range(4):
  k=1-2*(i%2)
  xx=x+21*sin(i*24)
  yy=y+96+103*i
  with at(c,xx,yy,k,.14*sin(5*i+t),1):
   poly(c,'375b45',[(0,0),(32,-36),(28,-65),(67,-49),(96,-91),(108,-79),(132,-104),(168,-96),(216,-127),(185,-61),(154,-54),(158,-28),(87,-13),(56,1)])
   stroke(c,'e3be71',(0,0),(192,-104),4)
   for j in range(5):
    stroke(c,'92a467',(33*j,-18*j),(50+28*j,-9-13*j),2.2)
 bloom(c,x,y,r,u,t,a)

def autumn(c,t):
 if t>=162.97:
  chrysanthemum_sea(c,t)
  close_petal(c,t,162.97,1)
  close_petal(c,t,166.14,-1)
  return
 a=S(t,155.21,159.89);b=S(t,159.8,161.72);d=S(t,161.8,164.84)
 arc=sin(pi*a)
 x=788+25*sin(t*1.83)-286*arc;y=396+53*a+122*arc
 r=146+146*a-36*bell(t-159.87,.34)
 with at(c,800+171*arc,450-53*arc,1+.41*arc,-.145*arc):
  c.translate(-800,-450)
  rubble(c,t,a,b,d)
 if t>=160.32:
  flowerstem(c,t,x,449,292,.209)
  corolla(c,t)
  close_petal(c,t,162.97,1)
  return
 for i in range(48):
  xx=(79*i+52*int(t*.01)+19*sin(i+t*.9))%1600
  yy=(37*i-t*42)%903
  oval(c,Y,xx,yy,1+4*abs(sin(i)),a=.32)
 halo(c,x,y,305+337*b,'e58017',.48+.38*b)
 flowerstem(c,t,x,y,r,.071+.138*a)
 for j in range(8):
  u=(j*.38+a*.88)%1
  xx=1933-2256*u
  yy=856+124*sin(t+7*j)+121*cos(j*1.6)
  stroke(c,'142924',(xx,995),(xx-127,yy-226),31,0)
  stroke(c,'647147',(xx-5,995),(xx-127,yy-226),4,0)
 if t<160:
  stamp(c,'九月八',1333,244,53,S(t,156,156.9)*(1-S(t,159.2,159.9)))
def cloth(c,t):
 # The last petal grows into brocade and slips onto an empty garment stand.
 x=2171*(1-S(t,177.72,178.49))
 settle=S(t,178.49,179.63);jolt=bell(t-179.33,.17)
 span=1.22-.62*settle
 y=31+190*settle+27*jolt
 with at(c,788+x,y,span,-.25*(1-settle)):
  for side in (-1,1):
   with at(c,0,0,side,0,1):
    d=116*sin(t*5+side)*(1-settle)+14*sin(t*3.1)
    poly(c,'f7bc36',[(0,0),(125,-86),(186,-9),(403,49),(810+d,356),(1210+d,930),(-17,1546)])
    poly(c,'b86b1d',[(417,69),(809+d,356),(1112,735),(1215,1420),(853,864),(622,310)])
    poly(c,'b46218',[(182,0),(134,217),(364,1314),(132,736),(0,414),(0,0)])
    poly(c,'723318',[(0,0),(161,-75),(123,32),(0,245)])
    poly(c,'fce787',[(175,-48),(207,26),(3,318),(-4,246)])
    line(c,Y,9,[(141,-69),(148,7),(3,219)])
    for i in range(15):
     xx=146+23*i
     line(c,'e79227' if i%3 else W,8,[(xx,11),(xx+114+d,143,xx+197,296,xx+95+28*i,1267)],.54)
    for i in range(8):
     xx=214+109*i
     yy=138+68*i
     with at(c,xx,yy,.69,.5):
      for j in range(11):
       with at(c,0,0,1,j*TAU/11):
        poly(c,'e38522',[(0,0),(-11,-32),(2,-63),(12,-36)])
        stroke(c,'fae792',(0,0),(2,-63),2.5)
      oval(c,'fde484',0,0,11)
  poly(c,D,[(-127,-69),(0,-137),(137,-72),(6,140)])
  stroke(c,Y,(-138,-70),(139,-72),8,1)
  line(c,Y,8,[(0,-141),(21,-191,76,-119,21,-99),(-3,-89),(-4,-67)])
  
def goblet(c,t,u):
 # Northern celadon. The reflected gate breaks apart into three rings.
 with at(c,816,701,1+.31*S(u,.38,.84)):
  oval(c,K,0,41,365,43)
  oval(c,'bad0a6',0,0,135,26);box(c,'517068',-114,-53,228,49)
  oval(c,'2d5457',0,-22,123,27);oval(c,'dece97',0,-31,121,21)
  poly(c,grad(-313,0,317,0,'6c8976','f2dfac','7d9d84','496b66','193e43'),[(-319,-264),(-256,42,236,53,319,-264)])
  for i in range(3):
   line(c,'184b47',5-i,[(-314,-253+i*8),(-282,-117+i*8,283,-117+i*8,314,-253+i*8)])
  overhead=S(t,183.05,184.29)
  c.translate(0,-268)
  c.scale(1,1+2.28*overhead)
  c.translate(0,268)
  oval(c,'fff1bd',0,-268,321,91)
  oval(c,'567b63',0,-268,303,82)
  oval(c,'694520',0,-263,286,69)
  oval(c,grad(0,-326,0,-196,blend('fcaf35','c5d9c8',overhead),blend('c35320','6e898e',overhead),blend('4f2619','2a4651',overhead)),0,-260,282,64)
  for j in range(3):
   v=lin(u,.34+j*.059,.97+j*.059)
   r=9+266*v
   with at(c,0,-259,1,0,.215):
    c.arc(0,0,r,0,TAU);tint(c,W,(1-v)*.87);c.set_line_width(4.8);c.stroke()
  for i in range(29):
   x=(i*53%395)-199;y=-292+67*(.5+.5*sin(t*4+i))
   stroke(c,W,(x,y),(x+35*cos(i*73),y),2.7-2.16*overhead,.04,.6)
  if u<.35:
   xx=330*(1-S(u,0,.34))
   line(c,'ffe179',21,[(xx+113,-773),(xx+52,-446,-46,-537,0,-262)])
  if .25<u<.66:
   for j in range(64):
    q=lin(u,.25+j*.0009,.52+j*.002)
    xx=212*sin(j*83)*q
    yy=-260-(53+104*cos(j*193)**2)*sin(q*pi)
    stroke(c,W,(xx,yy),(xx-11*cos(j),yy+15),5,.14,.97-q*.89)

def banquet(c,t):
 u=lin(t,179.92,184.50)
 drift=1-S(t,179.9,181.94)
 with at(c,800+213*drift-94*S(t,182.1,183.5),450+91*drift,1.21+.27*drift,-.053*drift):
  c.translate(-800,-450)
  interior(c,t)
 if t<179.92:
  cloth(c,t)
  inscription(c,'宋','陈桥驿','960',1339,184,S(t,178.49,178.87))
 else:
  p=S(t,180.8,182.97);w=S(t,183.05,184.39)
  box(c,'782c1e',0,602,1600,360)
  for j in range(10):stroke(c,'ad5624',(0,608+34*j),(1600,608+34*j),2,1)
  if u>.19:
   for k in (-1,1):
    off=sin(pi*p)
    z=1.72+.54*w-.43*k*off
    with at(c,800+k*(1192-647*p+403*w)-163*off,373,-k*z,0,z):
     men(c,t,k,.05+.26*p-.19*w)
  with at(c,800-282*drift+119*sin(pi*p),697,1.52-.88*p+2.21*w,-.03*drift):
   c.translate(-800,-697+248*w+81*drift)
   goblet(c,t,u)
  flecks(c,t,61,0)

def snow(c,t,n=165):
 for j in range(n):
  a=.24+.75*((j*17)%73)/73
  x=(j*54.1-t*185*a)%1760-80
  y=(j*38.86+t*364*a)%1042-72
  stroke(c,'d7e6da',(x,y),(x-8*a,y+17*a),a*5.3,.26,.73)

def winter(c,t):
 p=S(t,184.5,186.48);r=S(t,186.14,187.72)
 with at(c,800-143*p,450+182*(1-p),1.26+.86*(1-p),.09*(1-p)):
  c.translate(-800,-450)
  bridge(c,t,p)
  procession(c,t-184,683,707-369*p)
 if t<185.15:
  u=S(t,184.5,185.15)
  for j in range(3):
   c.arc(800,467,498+j*118+527*u,0,TAU)
   tint(c,'d7e6da',.47*(1-u));c.set_line_width(8);c.stroke()
 box(c,D,0,0,1600,900,.23+.21*r)
 inscription(c,'靖康','汴京','',1355,162,(1-r))
 if r>0:
  with at(c,256-674*(1-r),378,2.16):
   men(c,t,0,.04+.28*r)
  letter(c,t,1210+1351*(1-r),321,1.31,-.113)
 snow(c,t)

def letter(c,t,x,y,s,rot=0):
 with at(c,x,y,s,rot):
  poly(c,grad(-150,0,144,0,'b97338','f6de9f','d8a551'),[(-181,-226),(149,-229),(158,236),(-178,232)])
  for j in range(4):
   line(c,'864728',2,[(-151+6*j,-205),(-139+6*j,206)])
   line(c,'864728',2,[(136-6*j,-205),(130-6*j,206)])
  for i in range(6):
   for j in range(11):
    xx=-112+36*i;yy=-179+27*j
    if i==1 and j>7:continue
    for b in range(3):
     rr=sin(53*i+12*j+b*31)
     stroke(c,'553525',(xx-6+b*6,yy+rr*8),(xx+13*rr,yy+11+rr*6),3.6,.36)
  stamp(c,'急',-83,132,46)

def rider(c,x,y,s,t):
 # A courier at full gallop. Hind and fore legs fold on different beats.
 q=t*12.5
 with at(c,x,y+9*sin(q),s,.027*cos(q)):
  for j in range(4):
   side=1 if j%2 else -1
   phase=q+j*2.15
   a=1.19*sin(phase)
   b=1.04*sin(phase-.64)+side*.35
   X=side*107;Y0=-119;U=X+83*sin(a);V0=Y0+71*cos(a)
   X2=U+89*sin(b);Y2=V0+83*cos(b)
   h=K if j<2 else '603221'
   line(c,h,18,[(X,Y0),(U,V0),(X2,Y2)])
   poly(c,h,[(X-31*side,Y0-29),(U-7*side,V0+9),(U+7*side,V0-7),(X+31*side,Y0-8)])
   stroke(c,Y,(X,Y0),(U,V0),4)
   stroke(c,K,(X2-5,Y2-6),(X2+15,Y2+7),19,.83)
  with at(c,0,-190,1,-.08+.064*sin(q)):
   poly(c,'26403f',[(-43,-88),(-76,-51),(-110,-34+16*sin(q)),(-59,-31),(-24,-68)])
   poly(c,K,[(-71,2),(-45,-91),(23,-119),(63,-79),(37,13)])
   poly(c,'364b46',[(-52,-2),(-38,-84),(12,-104),(32,-63),(12,0)])
   line(c,Y,5,[(-51,6),(-41,-75),(8,-107)])
   poly(c,'c2773a',[(0,-117),(31,-146),(56,-123),(50,-109),(33,-103),(21,-88)])
   oval(c,'e4ac57',33,-134,21,27);oval(c,K,23,-151,31,18)
   poly(c,'f0b667',[(40,-137),(60,-123),(46,-121)])
   stroke(c,D,(35,-133),(52,-132),3.8,.41)
   stroke(c,'894124',(29,-121),(43,-110),5)
   oval(c,Y,25,-162,9,12)
   for i in range(5):
    line(c,'d9a04f',2,[(-33+i*4,-94),(6+i*4,-102),(34+i*4,-85)])
    line(c,'9b824c',2,[(-30,-25+i*7),(31,-32+i*7)])
   poly(c,K,[(1,-148),(42,-156),(72,-144),(14,-144)])
   stroke(c,'632718',(35,-139),(50,-138),3.2,.51)
   poly(c,'ffdc8e',[(37,-132),(43,-136),(51,-132)])
   oval(c,K,46,-133,2.4,2.8)
   stroke(c,'753522',(41,-114),(50,-114),2.2,.46)
   stroke(c,'d39947',(6,-142),(-46,-134),4)
   line(c,'ac6436',19,[(32,-73),(73,-34),(124,-53)])
   line(c,Y,4,[(21,-88),(71,-41),(125,-59)])
   line(c,K,2,[(114,-50),(208,25)])
   import filigree
   filigree.robe(c,t)
  for i in range(14):
   y0=-136-i*3
   line(c,K,6,[(-107,y0),(-168,y0-59,-168,y0+43,-274-24*sin(q*.31+i*.25),y0+29+39*sin(q*.67+i*.18))])
  poly(c,'773822',[(-111,-97),(-191,-121,-172,-201,-98,-196),(-34,-186,32,-184,76,-192),(148,-247),(199,-262),(237,-198),(222,-177),(199,-178),(168,-206),(146,-119),(116,-83),(44,-81),(-38,-95)])
  poly(c,'aa572b',[(-103,-179),(-48,-150),(72,-162),(136,-211),(84,-116),(20,-95),(-34,-124)])
  line(c,Y,4,[(-127,-187),(-94,-192),(24,-169),(75,-188),(146,-245),(193,-250)])
  poly(c,D,[(98,-208),(144,-251),(182,-286),(174,-254),(193,-275),(192,-255),(161,-240),(136,-197),(106,-184)])
  oval(c,W,188,-231,4)
  line(c,R,9,[(178,-246),(157,-209),(111,-191),(55,-209)])
  line(c,Y,4,[(152,-243),(195,-199),(220,-195)])
  line(c,'9d5730',6,[(-141,-122),(-108,-170,-92,-89,34,-103)])
  poly(c,'a02417',[(-78,-206),(58,-202),(36,-139),(-63,-144)])
  for i in range(6):
   x0=-59+i*16
   line(c,Y,2,[(x0,-182),(x0+5,-165),(x0+14,-184)])
   stroke(c,'e69d4e',(x0,-144),(x0-11,-128),4)
  for i in range(6):stroke(c,'ce7630',(-135+i*9,-166),(-129+i*9,-119),2)
  line(c,Y,4,[(-72,-191),(-57,-149),(27,-149),(47,-190)])
  filigree.mail(c,t)
  line(c,K,22,[(0,-210),(54,-166),(13,-94),(37,-93)])
  stroke(c,Y,(56,-168),(10,-98),5)
def summons(c,t):
 u=S(t,187.54,190.71);v=S(t,190.7,193.76);z=S(t,193.44,194.24)
 # Four beats. Catch the courier, follow the hooves through the shallows,
 # shoot up into the saddle, then let him outrun the camera past the moorings.
 hoof=189.06<=t<190.68
 saddle=190.68<=t<192.27
 p=lin(t,187.54,189.06);d=lin(t,189.06,190.68)
 e=lin(t,190.68,192.27);g=lin(t,192.27,193.77)
 if hoof:
  rx=1057-621*d;ry=601+51*cos(12.5*t)
  scale=3.35+.84*d;angle=-.05+.098*d
 elif saddle:
  rx=513+304*e;ry=1347-158*e
  scale=3.41-.56*e;angle=.092-.148*e
 else:
  rx=122+729*S(p)+1045*g*g
  ry=703-41*sin(pi*p)+62*g;scale=1.06+.6*S(p)+.31*g
  angle=-.106*sin(pi*p)+.146*g
 back=1.34+1.42*hoof+.19*saddle
 if saddle:box(c,'344f5b',0,0,1600,50)
 with at(c,800+127*cos(t*1.8),450+179*saddle-592*hoof,back,angle):
  c.translate(-800,-450)
  shallows(c,t)
 with at(c,800,450,1,angle):
  c.translate(-800,-450)
  if t<193.98:
   rider(c,rx,ry,scale,t)
   for j in range(48):
    x=(74*j-t*1967)%1800-150;y=675+137*(.5+.5*cos(j*4))
    stroke(c,Y,(x,y),(x-104,y+5),3.9,.05,.57)
   if hoof:
    for i in range(94):
     age=(t*2.07+i*.287)%1
     x0=(rx+scale*(124*(-1)**i+87*sin(i))-1133*age)
     y0=ry+61-(93+133*sin(6*i))*sin(pi*age)
     stroke(c,'faeac0',(x0,y0),(x0-42*age,y0-21+34*age),8*(1-age),.08,.93)
 if not saddle:marsh_edge(c,t)
 if t<193.63:
  for j in range(2):
   x=(4003-2548*(t-187.54)+j*419)%6029-617
   if -187<x<1881:
    with at(c,x,862,1,-.079):
     box(c,'122927',-42,-363,83,571)
     poly(c,'375149',[(-38,-343),(-23,-337),(-31,19)])
     oval(c,'735739',-1,-356,42,13)
     for i in range(5):stroke(c,'a88e59',(-48,-297+13*i),(48,-312+13*i),11,1)
 if z>0:
  box(c,D,0,0,1600,900,z*.68)
  letter(c,t,785+1765*(1-z),384,1.93,.05+.04*sin(t))
 if t>194.22:
  p=S(t,194.25,194.82)
  with at(c,838,356,1+3.4*(1-p),-.19):
   stamp(c,'莫须有',0,0,163,p)
  w=S(t,195.27,196.77)
  if w>0:
   for k in (-1,1):
    with at(c,812,433,k,0,1):
     poly(c,D,[(0,-623),(112,-315),(-94,-236),(28,17),(-66,187),(22,634),(-63+1324*w,741),(-78+1048*w,-623)],w)
   box(c,D,0,0,1600,900,w)
   for j in range(17):
    xx=(j*317-1391*t)%1810-132
    stroke(c,'dfb76f',(xx,413+153*sin(j*71)),(xx+164,399+153*sin(j*71)),3,.02,w*.5)
   for i in range(89):
    a=(i*37+t*73)%1600
    line(c,'b88747',2,[(a,928),(a+38,857,a-37,813+37*sin(i*3),a+51,744+80*cos(i*23))],w*.7)
   birds(c,t,1628-981*w,439-238*w,1.04+w,11,'b98445',-1)
 flecks(c,t,74,1)

def draw(c,t):
 if t<141.17:gate(c,t)
 elif t<147.42:stone(c,t)
 elif t<155.25:street(c,t)
 elif t<166.14:autumn(c,t)
 elif t<178.49:
  flight(c,t)
  close_petal(c,t,166.14,-1)
  if t>177.72:cloth(c,t)
 elif t<184.5:banquet(c,t)
 elif t<187.54:winter(c,t)
 else:summons(c,t)
