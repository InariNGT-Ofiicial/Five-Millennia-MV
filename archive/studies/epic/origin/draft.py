"""From the first crack of light to the beacons. All coordinates in the 1600x900 camera."""
from ink import *
from mountains import sky, sun, peaks, horizon, water, ridge, rushes, skiff, pine
from palace import hall, exile, walker, refugees
from faces import person, gown
from writing import stamp, letters, inscription
from swift import surge
from refrain import glint
from pull import joint
from verses import bristle

BR='a84a29'
H='f9bd68'
INK='09151b'
JADE='36675e'
MOSS='749781'
GLOW='fff1ae'
MAR='5e221e'

def arc(c,x,y,r,a,b,col,w=1.4,op=1):
 c.new_path();c.arc(x,y,r,a,b);tint(c,col,op);c.set_line_width(w);c.stroke()

def halo(c,x,y,r,col=H,a=.75):
 g=cairo.RadialGradient(x,y,0,x,y,r)
 for k,j in ((0,1),(.26,.57),(.73,.11),(1,0)):g.add_color_stop_rgba(k,*rgb(col),a*j)
 box(c,g,x-r,y-r,r*2,r*2)

def cinders(c,t,n=72,s=1):
 for i in range(n):
  p=(i*.763+t*(.32+.07*sin(i)))%1.
  x=(i*577+p*(167+89*sin(i*47)) +23*cos(i*94+8*t))%1750-90;y=943-p*1019
  stroke(c,W if i%3 else A,(x,y),(x+cos(i*2+7*t)*23,y+2+23*abs(sin(136*i))),s*(1+6*abs(sin(56*i))),0,(1-p)*.9)

def flame(c,x,y,s,t,j=0):
 with at(c,x,y,s):
  for k,col in enumerate(('9b231b','f34116','ff961d','ffdf67','fff5ac')):
   q=t*8+j*123.2+k*.73
   w=72-14*k;h=(282-55*k)*(1+.19*sin(q))
   u=85*sin(q*.61)*(1-.174*k)
   poly(c,col,[(-w,0),(-w*1.3,-h*.32,u-w,-h*.4,u,-h),(u+16,-h*.6,7,-h*.63,38-k*7,-h*.38),(w,-h*.5,w*1.2,-h*.24,w,0)],.92)

def shoulder(c,x,y,q,t,skin=K,ribbon=True,robe='265052'):
 # Back of a tied-haired traveller in three folds of wind-swept cloth.
 with at(c,x,y,q):
  u=sin(6*t)
  shadow=[(-19,-168),(19,-168),(19,-146),(45,-136),(57,-106),(42,-82),(31,-77),(50,-19),(61,0),(-91+8*u,0),(-34,-67),(-74+8*u,-57),(-39,-135),(-15,-148)]
  poly(c,skin,shadow);line(c,Y,1.6,shadow[0:9])
  poly(c,robe,[(-34,-128),(18,-143),(7,-82),(-7,-109),(-6,-53),(-54+2*u,-11),(-24,-77),(-57,-73)])
  poly(c,'122b30',[(-37,-123),(1,-126),(-36,-107),(-20,-80),(-51,-75)])
  oval(c,skin,1,-169,20,23);oval(c,skin,2,-192,10,9)
  for j in range(8):stroke(c,'a57a3b',(-20+j*4,-67),(-67+j*14+u*7,-3),1.5,0,.88)
  line(c,Y,2,[(-37,-131),(24,-124),(38,-100)])
  line(c,Y,1.8,[(0,-191),(20,-180),(18,-155)])
  if ribbon:
   streamer(c,6,-153,114,12,t,R,.4,34)
   streamer(c,6,-152,145,5,t,A,2,13)

def ornament(c,x,y,s,t,k=0):
 with at(c,x,y,s):
  for d in (-1,1):
   with at(c,0,0,d,0,1):
    line(c,Y,3,[(0,0),(23,-50,84,-31,54,6),(42,20,20,1,37,-10),(48,-14,45,-2,41,-2)])
    line(c,Y,2,[(0,3),(8,-6),(8,20),(61,19),(71,2),(98,-4)],.86)
    stroke(c,W,(47,-25),(102,-20),3.4)
  poly(c,Y,[(0,-28),(11,-3),(0,16),(-11,-3)])
  oval(c,R,0,-4,5)
  if not k:glint(c,0,-4,8+4*sin(4*t))

def diadem(c,t,skyborn=False):
 # Filigree sits in the same frame as the head. Pendants swing against the tilt.
 band='517c68' if skyborn else '852522'
 for i in range(11):
  x=-110+15*i;y=-139+abs(i-6)*3
  with at(c,x,y,.9,(i-6)*.17):
   L0=(75-8*abs(i-6))*(1.3 if skyborn else 1)
   stroke(c,Y,(0,11),(0,-L0),4,.56)
   poly(c,Y,[(-4,-L0+26),(-7,-L0+3),(0,-L0-14),(7,-L0+3),(3,-L0+26)])
   oval(c,JADE if skyborn else BR,0,-L0+3,3,8)
   oval(c,W,0,-L0-12,1.9)
 line(c,band,23,[(-112,-106),(-51,-149,32,-153,84,-104)])
 for k in (-1,1):line(c,Y,1.7,[(-112,-106+k*12),(-51,-149+k*12,32,-153+k*12,84,-104+k*12)])
 for j in range(5):ornament(c,-94+37*j,-113-18*sin(j*.73),.22,t,1)
 ornament(c,-38,-160,.64,t)
 for i in range(5):
  x=-111+8*i;y=-102-3*i
  with at(c,x,y,1,.04+.14*sin(5*t+i*.35)):
   for j in range(13-abs(2-i)*2):
    oval(c,Y,0,j*7,1.6,2.95);oval(c,W,-1,j*7,1)
   oval(c,A,0,j*7+7,3.6,7)
def robe(c,t,a,blink=0,skyborn=False):
 person(c,a,t,True,blink);gown(c)
 poly(c,'84241f' if not skyborn else '2c5144',[(-99,80),(-201,111,-181,136,-256,280),(-100,233),(-5,201)])
 for j in range(3):ornament(c,-139-j*20,135+j*42,.47,t,1)
 for j in range(6):line(c,Y,1.3,[(-134,96+j*3),(-72,108+j*3,5,192+j*2,30,248+j*2)])
 with at(c,0,0,1,a):diadem(c,t,skyborn)

def dragon(c):
 # Paired archaic spirals follow the eye around the title.
 for i in range(45):
  a=.052*i
  with at(c,0,0,1,a):
   w=3+34*i/44
   poly(c,JADE,[(0,-372-w),(-21,-368),(-32,-372+w),(29,-372+w),(32,-372-w)])
   line(c,'dcb364',2,[(-10,-372-w),(11,-372),(-9,-372+w)])
   if i%3==1:poly(c,Y,[(0,-374-w),(17,-407-w),(22,-374-w)])
   stroke(c,Y,(0,-373+w),(25,-372+w),2,1)
 with at(c,0,0,1,.052*44):
  with at(c,0,-371,1):
   poly(c,Y,[(-64,-32),(-107,-127),(-60,-76),(-23,-60),(-36,-118),(-9,-104),(6,-29)])
   pts=[(-33,26),(-4,-65),(39,-41),(79,-13),(113,-17),(121,6),(89,18),(24,13),(86,37),(41,51),(12,36),(-42,56)]
   poly(c,'18373b',pts);line(c,Y,4,pts)
   poly(c,'bd5428',[(-12,-60),(45,-35),(77,-18),(21,-15)])
   oval(c,W,29,-26,12,8);oval(c,K,32,-25,7)
   for i in range(4):stroke(c,Y,(24-9*i,-7),(14-20*i,62+12*i),4)
   line(c,Y,2,[(89,-12),(146,-104,153,-3,84,6),(126,52,202,-40,172,-79)])
   stroke(c,Y,(119,5),(107,24),4)

def title(c,t):
 u=S(t,0,.58);push=S(t,2.56,3.37)
 sky(c,'040e16','122f33','131919')
 halo(c,800,460,960,'237165',.54)
 with at(c,800,426,1.32-.32*u+.08*t+1.1*push):
  for i in range(8):arc(c,0,0,260+18*i,0,TAU,Y if i%3 else '599584',1.8,.36)
  for i in range(120):
   k=TAU*i/120-.18*t
   stroke(c,Y,(296*cos(k),296*sin(k)),((333 if i%4==0 else 305)*cos(k),(333 if i%4==0 else 305)*sin(k)),3,.6,.55)
  for i in range(2):
   with at(c,0,0,1,-.93+i*pi+.26*t+.34*u+.71*push):dragon(c)
  sun(c,0,0,267,True,t*.18)
  halo(c,0,0,484,D,.78)
 for i in range(3):
  clouds(c,t,-369*t+522*i,180+i*236,.93,'f2c785',.17,23+i)
 peaks(c,910,215*t-420,283,('14272a','336467','e5b56d'),17,True)
 for k in (-1,1):
  with at(c,800,411,k,0,1):
   streamer(c,905,217+70*sin(t),814,87,t,R,2,-33)
   streamer(c,1035,251,717,13,t,Y,3,-2)
 for i,ch in enumerate('上下五千年'):
  w=S(t,.025+.099*i,.32+.099*i)*(1-S(t,2.97-.04*abs(i-2),3.31))
  if w>.001:
   with at(c,800+(i-2)*(218+t*12+145*push),400+[-19,4,-11,0,-18][i]+(1-w)*170*cos(i*19),1+.38*(1-w),-.095):
    size=[233,244,303,253,233][i]
    letters(c,ch,5,9,size,D,0,edge=13,op=w)
    letters(c,ch,0,0,size,GLOW,0,edge=4,op=w)
 v=S(t,.64,1.08)*(1-S(t,2.71,3.04))
 if v:
  letters(c,'小少焱',800,625,54,W,2,edge=5,space=1.31,op=v)
  for k in (-1,1):
   stroke(c,Y,(800+k*127,626),(800+k*358,626),2*v)
   ornament(c,800+k*185,626,.38*v,t,1)
 cinders(c,t,91,.76)

def split(c,t):
 # Elbows solve between shoulders and a moving sky plane.
 q=S(t,3.35,4.33);y=419-387*q
 sky(c,'01252f','fee497','bd5120')
 sun(c,800,459-215*q,76+278*q,False)
 for i in range(38):
  a=TAU*i/38+.13*t; w=.015+.06*abs(cos(i*91))
  poly(c,W,[(800,319),(800+1400*cos(a),319+1400*sin(a)),(800+1400*cos(a+w),319+1400*sin(a+w))],.22)
 horizon(c,t,490*q,777,1)
 pts=[]
 for i in range(67):
  x=i*26-40
  pts.append((x,y+23*sin(i*6.6)+min(1,abs(x-800)/485)*113*sin(i*.68+4.4)))
 poly(c,INK,pts+[(1720,-30),(-144,-30)])
 line(c,A,19,pts);line(c,W,7,pts)
 for k in (-1,1):
  with at(c,800+255*k*q,400,k,0,1):
   p=[(241,-601),(111,-192),(156,-79),(117,-39),(157,11),(72,164),(161,182),(48,361),(22,602),(962,602),(961,-621)]
   poly(c,K,p);line(c,H,5,p)
   for i in range(36):stroke(c,'985433',(i*12+175,-120+sin(i*62)*138),(i*10+216,364-87*sin(i*51)),1+(i%8))
 z=.52+.49*q
 with at(c,800,810,z):
  # A colossal nameless body braces the two mountains.
  for k in (-1,1):
   with at(c,0,0,k,0,1):
    wrist=(332+133*(1-q),(y-810)/z+75)
    shoulder_=(135,-435);el=joint(shoulder_,wrist,232,222,1)
    for a,b,m,n in ((shoulder_,el,139,.67),(el,wrist,113,.68)):
     stroke(c,K,a,b,m+9,n);stroke(c,'713429',a,b,m,n)
     stroke(c,'b8532a',(a[0]-28,a[1]),(b[0]-16,b[1]),m*.47,.38)
     stroke(c,H,(a[0]-51,a[1]+16),(b[0]-30,b[1]+16),9,.28)
    oval(c,'7a3725',*el,47)
    with at(c,*wrist):
     poly(c,K,[(-46,17),(-58,-46),(-104,-80),(133,-82),(72,-48),(37,26)])
     for i in range(4):stroke(c,Y,(7+i*14,-56),(56+i*16,-76),5)
    poly(c,K,[(0,-503),(164,-443),(175,-388),(123,-278),(91,-230),(192,145),(-6,148)])
    poly(c,'803525',[(0,-474),(138,-450),(173,-418),(34,-349),(17,-288),(31,-403)])
    poly(c,BR,[(26,-426),(83,-446),(159,-426),(109,-407)])
    line(c,Y,3,[(31,-421),(105,-459),(198,-436)])
    for i in range(7):
     stroke(c,BR,(17,-356+18*i),(141-10*i,-376+i*26),18)
     stroke(c,H,(26,-247),(97+i*12,32-i*6),4)
    streamer(c,38,-251,229,20,t,R,k*3,105)
  oval(c,K,0,-520,70,84)
  for i in range(14):streamer(c,18,-552+i*6,204-47*sin(i),16,t*1.2,K,i*.13,72+72*cos(i*.58),'9b4e2e')
 for i in range(68):
  a=i*121.9;r=175+q*(311+578*abs(sin(91*i)))
  with at(c,800+r*cos(a),307+r*sin(a),6+13*(i%4),a+q*3):
   poly(c,K,[(-1,0),(-.4,-.9),(1,.3),(.1,.3)])
   stroke(c,Y,(-1,0),(-.4,-.9),.07)
 g=S(t,3.13,3.51)
 if g<1:
  for k in (-1,1):
   with at(c,800+k*990*g,0,k,0,1):
    p=[(16*sin(i*43)+i*2-26,i*41-45) for i in range(26)]
    poly(c,INK,p+[(1103,1118),(1103,-80)]);line(c,W,6,p)
    for i in range(4):line(c,BR,2,[(x+i*26,y) for x,y in p],.72)
 flecks(c,t,142,0)

def sculpt(c,t):
 u=S(t,4.88,6.5)
 sky(c,'104454','e7ca8e','9e4127')
 sun(c,413+98*u,276,321,True,t*.2)
 clouds(c,t,-267*u,183,.97,W,.37)
 peaks(c,850,140*u,387,('20505a','50746a','dbb969'),3)
 with at(c,437-130*u,332-32*u,1.79+.24*u):
  robe(c,t,.24-.36*u,bell(t-5.24,.17),True)
  # Mud figures leave her cupped fingers and acquire lives.
  with at(c,187+54*u,156-54*u,1,-.22):
   poly(c,'a85a31',[(-114,41),(-14,8),(71,5),(84,23),(58,32),(1,59),(-83,87)])
   poly(c,'fdc47b',[(-97,43),(-23,11),(16,5),(82,8),(42,33),(3,40),(-95,76)])
   for i in range(4):
    x=110-8*i;y=-11+11*i
    stroke(c,'9c542c',(23,14+6*i),(x,y),15,.56)
    stroke(c,'ffd380',(22,12+6*i),(x,y-1),13,.61)
    oval(c,H,x,y-1,4)
   poly(c,'ffd380',[(-53,22),(-30,3),(6,-11),(26,-30),(36,-29,42,-25,33,-17),(7,11)])
   poly(c,JADE,[(-249,59),(-99,16),(-69,98),(-221,214)])
   stroke(c,Y,(-99,16),(-69,98),6,1)
   halo(c,56,-21,134,Y,.8)
 for i in range(17):
  p=lin(t-4.91-.061*i,0,1.37)
  if p<=0:continue
  x=897+502*p+117*sin(i*71)*p;y=601-193*u-p*(510+130*cos(i*77))
  with at(c,x,y,.52*(1-.7*p)*S(p,0,.13)+.0001,.2*sin(i+7*p)):
   oval(c,'ce5f28',0,-145,18,23)
   for a,b,w in [((0,-117),(0,-58),40),((-7,-62),(-18-14*sin(i+p*9),0),23),((7,-62),(24+14*sin(i+p*9),0),23)]:stroke(c,'a85429',a,b,w,.76)
   for k in (-1,1):stroke(c,BR,(k*5,-109),(k*77,-114+44*sin(p*9+i)),19,.47)
   stroke(c,W,(-9,-117),(-4,-62),5)
   arc(c,0,-147,20,pi,TAU,W,3)
 flecks(c,t,88,1)

def sands(c,t):
 u=S(t,6.37,8.04);v=S(t,7.91,9.16)
 sky(c,'132c37','df782f','f29e44')
 sun(c,1060-396*u,247-130*v,155+136*u,False,.52*t)
 horizon(c,t,651*u,650-88*u,1)
 # A narrowing valley of loess in forced perspective.
 with at(c,800,442-135*u,1,.182*(1-u)):
  box(c,grad(0,0,0,671,'ba6228','6c3022','291e20'),-1442,0,2813,911)
  p=[];m=[]
  for i in range(153):
   a=i/152;d=15+319*a**2
   x=102-175*u+sin(12*a+t*1.7)*(.13+a**2)*445
   y=821*a*a;p.append((x+d,y));m.append((x-d,y))
   if i%3==1:
    for k in (-1,1):
     xx=x+k*d
     poly(c,'4f2721' if i%2 else '883a24',[(xx,y),(k*1000,y-32),(k*1000,y+12),(xx,y+3)])
     stroke(c,Y,(xx,y),(xx+k*300,y+9),1+a*4)
  poly(c,grad(0,0,0,673,'fafa9d','ffce57','d57627'),p+m[::-1]);line(c,W,3,p);line(c,Y,3,m)
  for i in range(71):
   j=int(((i*.571+t*.24)%1)*151)
   a=vec(m[j],p[j],.52+.32*sin(i))
   stroke(c,W,a,(a[0]+52,a[1]+1),3,0,.59)
 birds(c,t,1280-430*u,139,1.36,11)
 for k in (-1,1):
  with at(c,800+k*(271+786*v),922,-k,0,1):
   for i in range(7):
    with at(c,-96*i,0,.69+sin(i*33)*.16+.74*u,-.33+.065*sin(i+t)):
     h=-511+28*i
     stroke(c,K,(0,55),(3,h-18),9,1)
     oval(c,Y,3,h-15,8)
     streamer(c,0,h,263,96,t,R if k==1 else JADE,i,26)
     streamer(c,0,h+21,223,12,t,Y,i,18)
  with at(c,800+k*(601+113*(1-u)),925,.89+.33*u,-.1*k):
   shoulder(c,0,0,1.97,t)
 if v>0:
  with at(c,0,(1-v)*486):
   ridge(c,t*-160,772)
   for i in range(12):
    x=(i*282+275*v)%1930-197;s=.52+.36*sin(i*36)
    hut(c,x,770,s,True)
    if i%3:flame(c,x+80,774,s*.93,t,i)
   for i in range(7):walker(c,328+i*126,786,.63,t*.82+i*.82,i)
 inscription(c,'传说','黄河','',1286,135,S(t,6.5,6.86)*(1-S(t,8.86,9.35)))
 cinders(c,t,80)

def hut(c,x,y,s,lit=False):
 with at(c,x,y,s):
  box(c,'743623',-96,-132,190,132)
  box(c,'ed9a39' if lit else K,-15,-99,53,99)
  for i in range(14):stroke(c,'ab552e',(-83+i*12,-128),(-88+i*12,-3),3,1,.67)
  poly(c,K,[(-148,-100),(-28,-217),(25,-222),(148,-104)])
  for i in range(30):
   u=i/29-.5
   stroke(c,'bd6f33' if i%4 else '66382a',(u*56,-221),(u*288,-96+6*sin(24*i)),5,.82)
  line(c,Y,3,[(-144,-99),(-27,-221),(27,-221),(144,-99)])
  stroke(c,K,(-106,0),(-106,-116),11,1)

def glyph(c,k,n,h=K):
 trails=(
  [[(-58,-95),(-58,92),(58,92),(58,-95),(-57,-95)],[(-52,-6),(52,-6)]],
  [[(0,-103),(0,79)],[(-83,-38),(80,-38)],[(0,-23),(-74,78)],[(0,-23),(71,78)],[(0,80),(-20,108)],[(0,80),(29,108)]],
  [[(0,-107),(-8,27),(-86,104)],[(-10,25),(71,95)]],
  [[(-22,-101),(-72,76)],[(-58,-11),(45,-11)],[(24,-98),(68,90)]],
  [[(-83,72),(79,72)],[(0,66),(0,-109)],[(-69,69),(-69,-52)],[(64,71),(64,-52)]],
  [[(-78,-14),(73,-14)],[(0,-104),(0,90)],[(0,-48),(-78,-109)],[(0,-48),(82,-98)],[(0,37),(-78,93)],[(0,37),(78,93)]]
 )[k%6]
 for i,p in enumerate(trails):
  for j in range(len(p)-1):
   v=lin(n*len(trails)-i, j/(len(p)-1),(j+1)/(len(p)-1))
   if v>0:
    a=p[j];b=vec(a,p[j+1],v);stroke(c,h,a,b,17,.64);line(c,h,7,[a,b])
    stroke(c,h,(a[0]-11,a[1]),(b[0]-6,b[1]+8),1.5)
def record(c,t):
 # Oracle marks separate from their burnt ground and become the ten suns.
 u=S(t,9.36,10.72)
 sky(c,'b7743d','ffd989','a66138')
 for j in range(11):
  x=497*j-780-t*52
  with at(c,x,-48,1,.08):
   p=[(0,0),(410,0),(432,890),(161,1031),(-61,908)]
   poly(c,'f5c474' if j%2 else 'f3c780',p,.7);line(c,'ba7735',3,p)
   for i in range(16):stroke(c,'753623',(i*26,0),(i*26-61,916),3,.2,.26)
   for k in range(9):
    xx=(k*71)%370;y=k*112
    line(c,'ab6e32',2.7,[(xx,y-36),(xx-13,y),(xx+36,y+12),(xx+8,y+36)],.61)
 for i in range(12):
  x=136+179*(i%4)-64*u;y=172+238*(i//4)
  with at(c,x,y,.72,-.07+.04*sin(i*121)):
   glyph(c,i+2,S(t,9.2+i*.082,9.51+i*.082))
 # Ink on the last oracle bone sits against the scribe's thumb.
 with at(c,962-33*u,369,.97+.42*u,-.25+.28*u):
  poly(c,'9f5830',[(-134,-260),(49,-244),(153,-134),(133,273),(-118,265),(-182,107)])
  poly(c,W,[(-132,-256),(47,-240),(141,-131),(112,267),(-91,248),(-162,111)])
  for j in range(14):
   line(c,BR,.98,[(j*16-102,-124),(j*16-124,168),(j*16-90,248)],.25)
  glyph(c,0,S(t,9.78,10.54))
  for i in range(3):
   poly(c,'b25c31',[(-165,105+32*i),(-70,143+27*i),(-122,176+23*i),(-176,149+27*i)])
   stroke(c,H,(-160,125+28*i),(-85,149+26*i),25,.8)
 with at(c,1447-65*u,335, -1.85,.02,1.85):
  person(c,.23+.074*cos(5*t),t,False,bell(t-9.83,.07));gown(c,True)
  poly(c,K,[(-31,41),(67,63),(98,52),(77,114),(23,137)])
  for j in range(8):line(c,Y,1.1,[(j*8,48),(j*9+22,123-3*j)])
 v=S(t,10.43,10.85)
 if v:oval(c,grad(881,151,908,628,R,A),933,366,1747*v)
 flecks(c,t,51,1)

def shooting(c,t):
 u=S(t,10.74,12.43)
 sky(c,'7a211d','f67c33','eead47')
 sun(c,844+187*u,343,507-250*u,False,t*.25)
 # Nine burning suns fall away on different parabolas.
 for i in range(9):
  p=lin(t,10.69+i*.088,11.59+i*.083)
  x=847+cos(TAU*i/9)*562+(.5-(i%2))*548*p
  y=333+sin(TAU*i/9)*241-388*p+1281*p*p
  if y>1110:continue
  with at(c,x,y,.88+.19*cos(i*7)):
   if p>.19:
    for j in range(13):
     a=j*1.1+3*p
     stroke(c,'ffe190',(72*sin(a),0),(62*sin(a),-561*(.58+.4*cos(j*81))*p),17,0,.44)
   sun(c,0,0,94-31*p,i%2==1)
 peaks(c,707,424*u,372,('3a2424','944431','e7af48'),19)
 ridge(c,t*107,704)
 with at(c,721-132*u,714,1.84+.76*u,-.133):
  shoulder(c,0,0,1,t,INK)
  with at(c,12,-132,1,-.36-1.11*u):
   stroke(c,K,(0,0),(138,0),47,.34)
   for j in range(4):stroke(c,K,(130,j*4-6),(155+7*cos(j),-5+j*4),6)
   stroke(c,Y,(0,-22),(151,-4),4)
  streamer(c,16,-148,222,18,t,R,1,42)
 cinders(c,t,118)
 
def bird(c,t,s,flap=1):
 # Wing coverts rotate at the wrist, each primary trails the wing beat.
 w=.81*sin(8*t)*flap
 with at(c,0,0,s,.08+.12*cos(8*t)):
  def wing(far):
   phase=1 if far else -1
   a=-.69*phase+w-.42
   h='823423' if far else '202e30'
   with at(c,-21,0,1,a-1.12):
    poly(c,h,[(-11,-30),(69,-42),(122,-22),(150,14),(61,46),(9,21)])
    for k in range(12):
     xx=85-k*2;y=-28+k*6
     with at(c,xx,y,1,-.24+.086*k-.14*cos(8*t-.21*k)):
      r=153-4*k
      poly(c,h,[(0,-8),(r*.64,-18,r,2,r+21,27),(r*.82,12,r*.6,23,-9,13)])
      stroke(c,GLOW,(4,8),(r+6,19),2.6)
      poly(c,A if not far else Y,[(r*.6,2),(r*.84,6),(r*.71,10)])
    line(c,Y,3,[(11,15),(53,-33,87,-32,109,-17)])
    for k in range(6):
     stroke(c,H,(27+k*9,0),(33+k*9,35),3)
  wing(True)
  for j in range(7):
   with at(c,-62,8,1,-.38+.123*j+.12*sin(8*t+j*.44)):
    r=136+39*cos(j)
    poly(c,R if j%2 else K,[(0,16),(-r,-13,-r,26,-r-141,43),(-r-80,1,-125,-24,8,-11)])
    stroke(c,Y,(2,14),(-r-71,16),2.8)
  poly(c,'d47d32',[(-112,12),(-33,-17),(69,-17),(59,15),(24,38),(-36,29)])
  poly(c,K,[(-109,4),(-41,-27),(35,-18),(67,-47),(92,-34),(90,-6),(46,5)])
  poly(c,W,[(11,2),(48,-15),(78,-9),(35,24),(-65,13)])
  poly(c,Y,[(83,-29),(147,-5),(86,-1)])
  poly(c,K,[(91,-15),(139,-7),(92,-10)])
  oval(c,'8d4b29',114,-7,11,8);stroke(c,Y,(106,-12),(118,-14),3)
  oval(c,W,72,-28,6);oval(c,D,74,-28,3)
  poly(c,A,[(74,-45),(24,-83),(53,-48),(20,-63),(36,-31)])
  wing(False)
def crossing(c,t):
 u=S(t,12.28,14.06);v=S(t,14.02,15.69)
 sky(c,'15333b','eec06e','ff8954')
 sun(c,1041-623*u,258,231,False)
 clouds(c,t,-300*u,183,1.12,'f8bd74',.57)
 peaks(c,577,320*u,189,('284b4a','718463','efcf90'),14)
 water(c,t,831,517,930)
 x=L(-111,968,u)+501*v;y=406+83*cos(t*3.42)+186*v
 for i in range(6):
  surge(c,t,(430*i-382*t)%2410-280,636+46*(i%2),.61,t+i,JADE)
 bird(c,t,.001) if False else None
 with at(c,x,y,1,.17*cos(t*2.2)):
  bird(c,t,1.1+.75*u-1.24*v+.3*bell(t-14.02,.21))
 for i in range(3):
  surge(c,t,(858*i-718*t)%2440-221,924,1.36,t+i,'173b3f')
 flecks(c,t,95,1)

def flood(c,t):
 u=S(t,15.56,17.35);v=S(t,16.94,18.57)
 sky(c,'0c2730','8d9984','d37c41')
 sun(c,954-611*v,294,171,True,t*.1)
 horizon(c,t,686*v,633,2)
 water(c,t,798,582,944)
 for d in (-1,1):
  with at(c,800+d*17,0,d,0,1):
   for j in range(3):
    surge(c,t,83+129*j+(281+61*j)*u-535*v,716-j*15,1.88-1.36*u+.19*j,t+j,'235154' if j%2 else '183742')
 for j in range(3):
  x=1762-j*461-486*v
  y=702+18*j
  if x>2000:continue
  with at(c,x,y,.53+.24*v):
   poly(c,K,[(-151,3),(164,1),(218,47),(-292,43)])
   hut(c,0,3,1.05,True)
   for d in (-1,1):
    stroke(c,K,(145*d,-13),(145*d,-159),12,1)
   stroke(c,K,(-168,-133),(169,-133),11,1)
   oval(c,H,102,-68,12,18)
   halo(c,91,-76,93,Y,.35)
 ridge(c,-772*u,777)
 sc=2.52-.91*u
 with at(c,802-478*u,766,sc,0,sc):
  shoulder(c,0,0,1,t,INK)
  stroke(c,K,(59,0),(101,-235),6,1);stroke(c,Y,(56,0),(98,-235),2,.76)
  line(c,K,19,[(21,-139),(42,-89),(73,-95)])
  poly(c,'382820',[(-67,-162),(1,-206),(66,-162)])
  for j in range(-11,12):stroke(c,'c89554',(0,-207),(j*6,-163),2.4)
  streamer(c,-24,-124,128,21,t,'7a2c18',0,19)
 if t>16.98:
  for i in range(3):walker(c,-183+195*v+146*i+695,.0+779,.76+i*.094,t*.83+i,i+2)
 for i in range(136):
  x=(i*93+t*1345)%1821-180;y=(i*673+t*2184)%1167-211
  stroke(c,W,(x,y),(x-108,y-204),1.8,0,.52)
 inscription(c,'传说','治水','',1316,166,S(t,15.78,16.24)*(1-S(t,17.2,17.62)))
