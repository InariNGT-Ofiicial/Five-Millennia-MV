"""The unopened gate. All heights are measured from the foot of the stairs."""
from ink import *
from writing import inscription
from palace import hall
from empires_track import squat

def vault(c,q,rise,glow):
 box(c,grad(0,-50,0,954,blend('466869','051726',rise),blend('c38642','184959',rise),'f1af58'),-20,-60,1640,1100)
 cx,cy=800,38+375*rise
 glow(c,cx,cy,816,'ffba50',.66)
 # Astral rail, its graduated rim seen behind the gate and the clouds.
 with at(c,cx,cy,.87+.32*rise,-.17*q):
  for r,w in [(403,5),(410,2),(427,2),(518,2),(527,5),(622,1),(641,2)]:
   c.arc(0,0,r,0,TAU);tint(c,'ffdd84',.84);c.set_line_width(w);c.stroke()
  for j in range(144):
   with at(c,0,0,1,TAU*j/144):
    stroke(c,W,(429,0),(444 if j%6 else 511,0),2.5)
    if j%6:continue
    poly(c,Y,[(521,0),(560,7),(586,0),(560,-7)])
    oval(c,W,560,0,3.3)
 for j in range(120):
  x=(j*317.63+21*q)%1606;y=(j*97.09+rise*397)%929
  oval(c,W,x,y,1.2+j%3*.52,a=.42+.35*sin(q*3+j))

def curls(c,q,front,rise):
 # Curling banks roll below the lens faster than the vault itself.
 for k in (-1,1):
  for j in range(5):
   z=.71+.16*j+.18*rise+.15*sin(21*j+2*k)
   x=800+k*(639+118*sin(j*2+k+q*1.13)+front*(101-69*sin(j*82+k)))
   y=106*j+(.84+front*.38)*rise*327-68+48*sin(q*1.2+4*j+k)+front*165
   with at(c,x,y,z*k,-.15*k,z):
    edge=[(-222,7),(-151,10,-119,2,-111,-23),(-102,-58,-63,-69,-38,-49),(-24,-124,95,-159,123,-56),(154,-72,240,-64,260,-24),(650,1)]
    poly(c,('0c252a' if front else '294c50'),edge+[(650,111),(-30,45),(-39,16,-94,14,-222,7)],.95)
    line(c,Y,2.1,edge,.8)
    for m in range(4):
     r=55-5*m
     pts=[(42+cos(a)*(r-i*.81),-54+sin(a)*(r-i*.81)) for i in range(41) for a in [i*.167-2.92]]
     line(c,'e2bf7b',1.1,pts,.74)
     stroke(c,'ffd37a',(-75+13*m,5+6*m),(235+41*m,9+6*m),2.5,0,.57)

def gate(c,Q,q,g):
 # The aperture lies behind the leaves. The hinge edge stays immobile.
 def P(x,y):return Q(x,2510,y)
 poly(c,'fff6b8',[P(-515,781),P(515,781),P(515,1910),P(-515,1910)])
 for k in (-1,1):
  def p(x,y):return P(x*k,y)
  def panel(x,r,y,h,col):poly(c,col,[p(x,y),p(r,y),p(r,y+h),p(x,y+h)])
  lip=4+127*g
  panel(lip,535,787,1140,'351b1c')
  for j in range(6):
   x=lip+(511-lip)*j/6
   panel(x,x+(511-lip)*.158,803,1093,('602619','71251a')[j%2])
   for m in range(8):
    y=865+m*139
    a,b=p(x+27,y);r=abs(p(x+39,y)[0]-a)
    oval(c,'2b1a18',a,b+2,r*1.18,r)
    oval(c,'cc8041',a,b,r,r*.8);oval(c,W,a-2*k,b-r*.4,r*.52,r*.28)
  for i,col,w in [(0,'fff7c8',11),(13,Y,3),(19,Y,2)]:
   line(c,col,w,[p(lip+i,797),p(lip+i,1907)])
  # A single divided bronze sun on the two leaves.
  for r,w,col in [(283,11,'341b1a'),(279,4,Y),(248,5,Y),(237,2,W),(149,11,'291916'),(148,3,Y),(119,3,Y)]:
   line(c,col,w,[p(lip+r*cos(a)*(1-g*.22),1337+r*sin(a)) for j in range(61) for a in [(j/60-.5)*pi]])
  for j in range(-6,7):
   a=pi*j/14
   poly(c,Y,[p(lip+r*cos(a+b)*(1-g*.22),1337+r*sin(a+b)) for r,b in [(136,0),(173,.071),(232,0),(183,-.054)]],.82)
  panel(508,756,797,1132,'14262a')
  for m in range(10):
   x=502+23*m;panel(x,x+15,790,1116,'315253' if m%2 else '603623')
  for y,h in [(807,72),(1780,25),(1834,48)]:
   panel(486,775,y,h,'bf7339');panel(481,781,y+h,8,W)
  for y in range(946,1740,90):
   line(c,Y,3,[p(628,y+92),p(565,y+44),p(628,y),p(698,y+44),p(628,y+92)])
   line(c,W,2,[p(628,y+62),p(607,y+45),p(628,y+27),p(653,y+45),p(628,y+62)])
 for i in range(2):
  y=1884+i*174;w=1000-155*i
  edge=[P(w*j/42,y+99*(j/42)**6) for j in range(-42,43)]
  poly(c,D,edge+[P(w*.66,y+196),P(-w*.66,y+196)])
  for j in range(-40,41):stroke(c,'fbae47',edge[j+42],P(w*.66*j/42,y+196),3,0,.7)
  line(c,'ffca6c',9,edge);line(c,W,2,edge)
  line(c,Y,8,[P(-w*.69,y+194),P(w*.69,y+194)])

def climb(c,q,t,flame,glow):
 rise=S(q,.36,1.75);ride=.84*S(q,-.06,1.72)+.16*S(q,1.31,2.77)
 z0=1695*ride;h0=109+z0*.335+35*rise;side=67*sin(ride*TAU)*(1-ride)
 wide=S(q,1.45,2.52)
 tilt=.047+.59*rise+.118*wide;co,si=cos(tilt),sin(tilt)
 def Q(x,z,h):
  d=z-z0;v=h-h0;s=(895-273*wide)/max(43,d*co+v*si)
  return 800+s*(x-side),448+s*(d*si-v*co)
 def T(x,z,u=0):return Q(x,z,z*.335+u)
 vault(c,q,rise,glow)
 curls(c,q,0,rise)
 g=S(q,1.42,2.644)*(1-S(q,2.613,2.711))
 gate(c,Q,q,g)
 if rise<1:
  for k in (-1,1):
   a,b=T(k*820,1720,-82)
   hall(c,a,b,1.25*970/max(250,1720-z0))
 for j in range(71,0,-1):
  z=35*j
  if z<z0+70:break
  if T(0,z+35)[1]<1020:
   poly(c,'9a5c32',[T(-1500,z),T(1500,z),T(1500,z+35,-12),T(-1500,z+35,-12)])
   poly(c,'381c1c',[T(-1500,z),T(-1500,z,-12),T(1500,z,-12),T(1500,z)])
   poly(c,'891e14',[T(-82,z),T(82,z),T(82,z+36),T(-82,z+36)])
   line(c,Y,1.65,[T(-471,z),T(471,z)])
  for k in (-1,1):
   if j%3==0:
    x=k*175
    line(c,Y,3,[T(x,z,55),T(x,z+105,55)])
    a,b=T(x,z,62);r=966/(z-z0)
    if -90<a<1690 and b<984:
     line(c,'6e2414',14*r,[T(x,z),T(x,z,61)]);oval(c,Y,a,b,9*r)
   if j%10:continue
   a,b=T(254*k,z,0)
   if -165<a<1765 and b<1200:
    with at(c,a,b,725/(z-z0)):squat(c,t+j,flame)
   # Foreground lacquer pillars converge overhead as the camera tilts up.
   for x,w,col in [(400,65,D),(393,53,'52221c'),(371,31,'9e391b'),(348,4,W),(368,5,Y)]:
    poly(c,col,[T((x+u)*k,z,h) for u,h in [(-w,0),(w,0),(w,1840),(-w,1840)]])
   for h in (32,84,122,717,743,830,1320):
    poly(c,'824428',[T(k*x,z,h+u) for x,u in [(318,0),(480,0),(480,22),(318,22)]])
    line(c,Y,4,[T(k*318,z,h),T(k*480,z,h)])
   # Two courses of brackets carry the gilt roof above each shaft.
   for w,h in [(81,1733),(106,1796),(136,1856)]:
    ledge=[T(k*(400+x),z,h+u) for x,u in [(-w,-8),(-w-9,39),(0,23),(w+9,39),(w,-8)]]
    poly(c,'2b231e',ledge);line(c,'ffcd68',4,ledge)
    for m in (-1,0,1):
     line(c,Y,3,[T(k*(400+w*m*.62),z,h+25),T(k*(400+w*m*.79),z,h+56)])
   crown=[T(k*(400+x),z,1901+u) for x,u in [(-183,32),(-101,62),(-29,147),(0,226),(29,147),(101,62),(183,32),(157,0),(-157,0)]]
   poly(c,D,crown);line(c,Y,3.5,crown)
   for m in range(-4,5):
    line(c,Y,1.6,[T(k*(400+m*34),z,1925),T(k*(400+m*6),z,2003)])
 curls(c,q,1,rise)
 cx,cy=Q(0,2510,1337)
 if g:
  glow(c,cx,cy,190+582*g,'ffac37',.68*g)
  for j in range(56):
   a=j*2.4+q*.08;d=.007+.021*(1+sin(j*57+q*5))
   y=L(cy,cy+117*sin(j*9),g)
   poly(c,'ffe28a',[(cx,y),(cx+1400*cos(a-d),y+1400*sin(a-d)),(cx+1400*cos(a+d),y+1400*sin(a+d))],g*(.13+.13*cos(j*65)))
  glow(c,cx,cy,285*g+1,'fff6ae',g*.87)
  stroke(c,'fffde0',(cx,cy-315),(cx,cy+475),8*g,1,g)
 if q>2.6:
  # One disappearing filament after the daylight has been shut out.
  stroke(c,'fffbd3',(cx,cy-251),(cx,cy+363),5,1)

def jade(c,t,seals,x,y,s,angle):
 # The paired jade coils sit directly on the bevel of the seal.
 with at(c,x,y,s,angle):
  with at(c):
   path(c,[(-110,-93),(86,-124),(116,-92),(116,92),(-110,92)]);c.clip()
   seals(c,t,t-74.6,1,0,0,1,0,'秦')
  poly(c,'1c504b',[(-85,-94),(-76,-112),(71,-136),(92,-112),(65,-100),(-61,-84)])
  for k in (-1,1):
   line(c,'25534c',15,[(-69,-107),(26,-168,93,-69,84,-162),(79,-201,35,-202,26,-163),(19,-142,38,-121,61,-143),(74,-161,58,-178,47,-163)])
   line(c,'e9d884' if k==1 else '66b1a0',2,[(-66,-108+4*k),(27,-166+4*k,98+k*4,-69,84+k*4,-162),(79,-203-k*4,35,-202-k*4,26,-163),(19,-142+k*4,38,-121+k*3,61,-143),(74,-161,58,-178,47,-163)])
  body=[(-72,-105),(-94,-141,-29,-111,-28,-159),(-16,-179,10,-166,16,-153),(38,-114,66,-144,71,-128),(86,-105,44,-98,13,-111),(-4,-117,-13,-116,-18,-110),(-28,-96,-50,-93,-72,-105)]
  poly(c,'114342',body);line(c,'f9db92',2.2,body)
  for j in range(7):
   x=-37+14*j;y=-119-9*cos(4+j*.63)
   line(c,'759f79',2,[(x-7,y-2),(x-4,y+6,x+6,y+6,x+8,y-2)])
  head=[(-91,-162),(-72,-168),(-61,-183),(-39,-189),(-63,-206),(-11,-189),(14,-208),(5,-181),(-13,-167),(-2,-141),(-27,-155),(-46,-146),(-42,-136),(-78,-136),(-81,-142),(-58,-146),(-90,-149),(-91,-162)]
  poly(c,'194545',head);line(c,'f6dc96',2.3,head)
  poly(c,'8bd4b0',[(-84,-158),(-64,-166),(-50,-180),(-31,-182),(-45,-166)])
  line(c,'edbc62',3,[(-60,-171),(-49,-165),(-36,-176),(-16,-177)])
  oval(c,Y,-51,-163,4);oval(c,D,-53,-163,2)
  for j in range(3):stroke(c,Y,(-33+j*7,-165),(-39+j*10,-141),2)
  line(c,'e8d07a',2,[(-85,-94),(-57,-88),(77,-104),(88,-119)])

def impact(c,t,seals,flame,embers,glow):
 strike=2351/30
 fall=lin(t,77.847,strike)**3;hit=t-strike
 z=S(t,78.021,strike);d=S(t,78.93,79.86)
 shake=sin(75*hit)*max(0,1-lin(hit,0,.24))**2*26 if hit>0 else 0
 box(c,grad(0,0,0,900,'030c14','091924',blend('07141c','4f1a13',z)),-50,-50,1700,1060)
 for i in range(76):
  x=(i*391.27)%1600;y=(i*119.2+hit*81+1100*fall)%955
  stroke(c,Y,(x,y),(x,y+3+124*fall*(1-z)),1+i%3,0,.62*(1-z))
 with at(c,0,shake):
  if z:
   for k in (-1,1):
    x=800+k*(529+618*(1-z))
    box(c,'48221c',x-289,-45,578,1030)
    for j in range(7):box(c,'7c261e',x-281+j*82,-50,66,1020)
    for j in range(35):oval(c,Y,x-248+j%7*82,151+j//7*142,9)
    stroke(c,Y,(x-k*281,-50),(x-k*281,982),6,1)
   top=659+361*(1-z)
   box(c,grad(0,top,0,980,'70321c',D),-24,top,1648,420)
   for j in range(4):box(c,'ca8742',-44,top+5*j*j,1700,2+j)
  s=.47+1.34*fall;x=800+10*s;y=379-51*S(t,77.33,77.93)+166*fall
  glow(c,x,y,191+317*fall,'e2852b',.085+.36*fall)
  pts=[(802+38*sin(j*32)+16*cos(j*4),-28+j*41) for j in range(26)]
  if not d:
   jade(c,t,seals,x,y,s,(1-fall)*(-.10-.093*sin(6*(t-77.333))))
  elif d<.92:
   # Each half of the actual jade object follows the new edge of its fracture.
   for k in (-1,1):
    with at(c,k*d*975,196*d*d):
     path(c,pts+[(800+k*960,1020),(800+k*960,-85)]);c.clip()
     jade(c,t,seals,x,y,s,0)
     line(c,'ec813b',17,pts)
  if hit<0:return
  shock=bell(hit,.078)
  glow(c,800,657,738,'ffbc48',shock)
  r=114+1430*S(hit,-.015,.37)
  with at(c,800,657,r,0,r*.105):
   for i in range(3):
    c.arc(0,0,.84+.09*i,0,TAU);tint(c,'ffcf73',(1-S(hit,0,.4))*.93);c.set_line_width(.014+.091*shock);c.stroke()
  for i in range(100):
   k=(-1)**i;v=hit*(.68+.55*sin(i*61)**2)
   a=800+k*(28+140*abs(cos(i))+v*(720+821*sin(i*41)**2));b=657-v*(193+1301*sin(i*7)**2)+v*v*1773
   stroke(c,W if i%6 else R,(a,b),(a-k*78*(1-d),b+19-192*v),1+i%6,0,1-d)
  u=S(hit,0,.61)
  fissure=pts[16-int(16*u):18+int(8*u)]
  line(c,'ed521b',18,fissure);line(c,W,6,fissure)
  for j in (7,11,13,15):
   if j<16-int(16*u):continue
   a,b=pts[j]
   k=1 if j==13 or j==7 else -1
   for i in range(6):
    p=a+k*(18+12*cos(i*9+j)),b-19*sin(i*13+j*5)
    stroke(c,Y,(a,b),p,5-i*.75,.76);a,b=p
  if d:
   for k in (-1,1):
    offset=[(x+k*975*d*(1+.12*sin(j*19)**2),y) for j,(x,y) in enumerate(pts)]
    poly(c,D,pts+offset[::-1]);line(c,Y,4,offset)
   ell=1-S(t,79.69,79.86)
   box(c,D,0,0,1600,900,1-ell)
   embers(c,t);glow(c,800,476,d*249+1,'d45518',.84)
   flame(c,800,583,1.42*d+.01,t)

def passage(c,t,battlements,flame,embers,glow,seals):
 q=t-74.6
 if t>=77.333:
  impact(c,t,seals,flame,embers,glow);return
 with at(c):
  if q<.29:
   w=18+1290*S(q,0,.291)**2
   with at(c,779,474,1+.022*(w-18)):
    c.translate(-779,-474);battlements(c,t)
   arch=[(779+x*w,474+y*w) for x,y in [(-1,1),(-1,-.53),(-.41,-1),(.41,-1),(1,-.53),(1,1)]]
   line(c,'56341e',w*.25,arch);line(c,Y,w*.038,arch)
   path(c,arch);c.clip()
  climb(c,q,t,flame,glow)
  embers(c,t+1.1*q,93,800,899)
  u=S(q,.24,1.425);v=S(q,1.45,2.74)
  x=780+33*u-8.3*v+101*sin(u*pi)
  y=404+114*u-139*v+45*sin(q*4)*(1-v)
  s=.43+1.04*u-v
  glow(c,x,y,228*s,'ffac3d',.4)
  jade(c,t,seals,x,y,s,-.23*(1-u)+.102*sin(4*q))
  inscription(c,'秦','咸阳','',1394,190,S(q,.29,.48)*(1-S(q,1.25,1.73)))
