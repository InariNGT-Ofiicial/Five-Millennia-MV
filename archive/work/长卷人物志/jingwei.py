"""追翎入海。All contact points are evaluated in bird space before camera projection."""
from ink import *
from mountains import sun
from origin_dawn import halo

GOLD='ffc965'
LIGHT='fff8c4'
TEAL='173942'
EMBER='df4524'
DROP=14.55
HIT=15.35

def plume(c,a,b,w,h,tone='df4524',stripe=True):
 x,y=a;dx=b[0]-x;dy=b[1]-y
 L=hypot(dx,dy)
 with at(c,x,y,1,atan2(dy,dx)):
  p=[(-w*.18,-w*.38),(.26*L,-w*1.4,L*.74,-w*.92,L,w*.11),
     (.79*L,w*.21,.55*L,w*.98,.09*L,w*.7),(-w*.19,w*.27)]
  poly(c,h,p)
  line(c,GOLD,.85,p[:2],.89)
  if stripe:
   poly(c,tone,[(.52*L,-w*.67),(.76*L,-w*.43),(.64*L,.12*w),(.43*L,.42*w)])
   line(c,LIGHT,1,[(.57*L,-.44*w),(.67*L,-.24*w),(.5*L,.25*w)])
  stroke(c,'edbc6c',(0,-w*.01),(L*.97,w*.06),1.5,.2)
  for j in range(4):stroke(c,'95b79f',(.13*L+j*.061*L,0),(.23*L+j*.061*L,-w*.49),.9,.07,.83)

def span(t,near):
 # The shoulder leads the elbow. The wrist and each primary trail the downstroke.
 phase=t if near else L(t,14.39,S(t,14.31,14.62))
 a=(phase-13.34)*6.55
 d=-1 if near else 1
 bend=.44+.94*cos(a)
 lag=.14+.98*cos(a-.47)
 root=(-14,-2)
 elbow=(-12+d*39-(14 if not near else 0),-51*sin(bend)-10)
 wrist=(elbow[0]+d*(23+41*cos(lag))-(29 if not near else 0),elbow[1]-67*sin(lag))
 fan=[]
 for i in range(12):
  b=.28+.89*cos(a-.76-.027*i)+.43-.101*i
  reach=115+66*sin(.25+.249*i)
  s=vec(wrist,elbow,i*.035)
  end=(s[0]+d*reach*cos(b)-31-(15 if not near else 0),s[1]-reach*sin(b))
  fan.append((s,end))
 return root,elbow,wrist,fan

def wing(c,g,near):
 root,el,wrist,fan=g
 ink=D if near else '511f22'
 blue=TEAL if near else '81312a'
 # Three overlapping tiers conceal the rotating joints.
 for i in reversed(range(12)):
  base,tip=fan[i]
  plume(c,base,tip,20-i*.32,blue if i%3==0 else ink,EMBER if i%2 else 'c04124')
 for i in reversed(range(8)):
  base=vec(el,root,i/8)
  end=vec(fan[-1][1],(root[0]-39,root[1]+37),.28+i*.088)
  plume(c,base,end,18,ink if i%2 else blue,GOLD)
 poly(c,blue,[root,el,wrist,vec(wrist,fan[7][1],.31),vec(el,fan[-1][1],.47),(root[0]-14,root[1]+23)])
 for i in range(10,-1,-1):
  base=vec(wrist,root,i*.083)
  end=vec(vec(wrist,fan[i][1],.51),vec(el,fan[-1][1],.4),i*.078)
  plume(c,base,end,14,blue if i%2 else ink,GOLD if i%3 else EMBER)
 for i in range(8):
  base=vec(root,el,i*.119)
  end=vec(vec(root,wrist,.67),vec(wrist,fan[0][1],.20),i*.14)
  plume(c,base,end,11,'117274' if near else 'af402a',GOLD,False)
 line(c,GOLD,3,[root,el,wrist,vec(wrist,fan[0][1],.6)])
 stroke(c,LIGHT,root,el,6,.1)

def body(c,t):
 for i in range(-3,4):
  tip=(-259-56*cos(i*1.53),23+22*i+32*sin(7*t+.38*i))
  plume(c,(-69,6),tip,15,D if i%2 else 'ad2f24',GOLD)
 for j in (0,1):
  line(c,'e43a1b',5,[(-44,18),(-68,36-j*8),(-97,31-j*11)])
  for k in range(3):stroke(c,'ff5b21',(-93,31-j*11),(-105,27+4*k-j*11),2.7)
 poly(c,'aa4326',[(-108,7),(-39,-54,22,-2,82,-39),(101,-12,74,34,16,36),(-80,18)])
 poly(c,'ffdf96',[(-80,5),(0,3,51,-19,81,-28),(79,18,46,43,-2,27)])
 for i in range(7):stroke(c,'d9702c',(66-i*7,3),(24-i*7,27),2.8,.17)
 poly(c,D,[(-113,3),(-39,-38),(24,-24),(52,-50),(88,-57),(86,-14),(53,5),(8,0),(-62,17)])
 for i in range(5):plume(c,(61,-29),(-32+i*11,-28-i*6),7,TEAL,GOLD,False)
 # Flame crest, ivory cheek stripe and an engraved rim around the eye.
 for i in range(4):
  plume(c,(83,-45),(17-i*9,-94+i*14+4*cos(6*t+i)),9,EMBER if i%2 else '9e2822',GOLD,False)
 poly(c,D,[(21,-9),(42,-48,68,-76,97,-51),(107,-43),(111,-18),(88,-10),(47,-3)])
 line(c,GOLD,1.8,[(29,-17),(54,-56,75,-67,97,-51),(105,-42)])
 for j in range(4):
  x=65+9*j;y=-51+.22*(j-1.5)**2
  poly(c,GOLD,[(x-7,y),(x,y-4),(x+3,y+1),(x,y+3)])
  oval(c,EMBER,x-1,y,1.55)
 line(c,'fff0a3',1.2,[(48,-40),(68,-47,89,-46,102,-41)])
 poly(c,LIGHT,[(96,-26),(87,-8,65,6,30,14),(68,-6),(46,0),(78,-21)])
 poly(c,'a72a24',[(40,-34),(71,-48),(100,-40),(76,-30)])
 stroke(c,LIGHT,(43,-42),(91,-36),3.4)
 for radius,col in [(10,GOLD),(8.4,D),(5,'cf5123'),(3.8,D)]:oval(c,col,84,-34,radius)
 oval(c,LIGHT,86,-37,2)
 for i in range(4):stroke(c,GOLD,(64-i*5,-33+i*4),(51-6*i,-32+i*5),.93)
 # Hinged lower beak. The stone touches both jaw edges in this very same frame.
 open_=S(t,DROP-.036,DROP+.106)
 with at(c,104,-12,1,.79*open_):
  poly(c,'fdf6d7',[(-6,-7),(21,5),(47,8),(26,12),(3,6)])
  line(c,GOLD,1.7,[(-4,1),(20,9),(41,9)])
 poly(c,'fffdea',[(98,-39),(113,-34,143,-28,164,-11),(140,-18),(123,-17),(104,-14)])
 poly(c,'f6d996',[(104,-14),(102,-23),(143,-20),(123,-17)])
 line(c,'fee8a3',1.1,[(98,-39),(113,-34,143,-28,164,-11)])
 stroke(c,'ab6e39',(103,-25),(150,-18),.86)
 oval(c,D,112,-29,3.6,1.2)

def pebble(c,x,y,a):
 with at(c,x,y,1,a):
  pts=[(-12,-2),(-7,-8),(3,-9),(11,-5),(14,3),(6,8),(-6,7),(-13,3)]
  poly(c,'622b21',pts);line(c,GOLD,.79,pts+[pts[0]])
  poly(c,'b75630',pts[0:4]+[(7,1),(-7,2)])
  poly(c,'e5903a',pts[0:3]+[(-2,-4),(-9,-2)])
  poly(c,'9e4028',[(-6,7),(5,2),(14,3),(5,7)])
  line(c,LIGHT,1.17,[(-10,5),(-4,1),(-5,-2),(2,-3),(4,-8)])
  line(c,GOLD,.91,[(-4,1),(2,1),(5,4),(9,3)])
  stroke(c,LIGHT,(7,-5),(10,1),.62,.12)

def swell(c,x,y,z,t,j,near=False):
 # A hollow crest and a tapering wake. No horizontal clipping plane across the spray.
 with at(c,x,y,z):
  h=132+33*cos(5*t+j)
  p=[(-523,68),(-274,56,-194,31,-93,-h*.61),
     (-36,-h*1.25,44,-h*1.08,84,-h*.39),
     (36,-h*.77,3,-h*.34,86,-9),
     (168,49,299,61,438,58),(189,62,54,123,-123,95),(-256,78,-373,64,-523,68)]
  poly(c,grad(0,-h,0,88,'517e78' if not near else '175061','143945','123445' if near else '21535b'),p)
  line(c,LIGHT,3.4,p[:3])
  for b in range(6):
   line(c,'94c4aa' if b%2 else Y,1.7,[(-379+b*19,69),(-157,53+b*9,-47-b*9,-h*.73,35-b*6,-h*.62-b*6)],.78)
  for i in range(43):
   p=(t*1.3+i*.177)%1
   xx=6+173*p+42*sin(i*61);yy=-h-34*p*(1-p)*(2+sin(i*17.8))+103*p*p
   stroke(c,LIGHT,(xx,yy),(xx-6,yy-2),3.1+sin(23*i),.2,1-p*.9)

def ocean(c,t,fall):
 p=t-12.37;u=S(t,12.39,13.42)
 zcam=781*p+407*fall
 eye=-112+184*u-183*sin(p*2.6)+131*fall
 horizon=508-144*u+99*sin(4*p)-192*fall
 altitude=104+89*sin(3.2*p+.2)+79*fall
 def P(x,z,h=0):
  k=964/max(14,z-zcam)
  return 800+k*(x-eye),horizon+k*(altitude-h)
 with at(c,800,450,1,.146*sin(4.3*p)*(1-fall)):
  c.translate(-800,-450)
  box(c,grad(0,-70,0,632,blend('99251d','0c2435',u),blend('ec7b33','2d6878',u),'f2c47b'),-240,-200,2080,1450)
  if u<1:
   x=1080-1810*u
   halo(c,x,315,565,GOLD,.82);sun(c,x,315-99*u,246,False,t*.1)
  for j in range(23):
   x=(273*j-p*(291+37*(j%4)))%2440-382;y=horizon-110-77*(j%5)+42*sin(j*78)
   line(c,LIGHT,2+j%7,[(x,y),(x+337,y+1)],.21)
   stroke(c,'c4e3df',(x,y),(x+243,y+139),67,.15,.085*u)
  box(c,grad(0,horizon,0,992,'eac583','317678','0a2334'),-250,horizon,2110,1500)
  for i in range(276):
   x=508*sin(i*3.53);z=(93.38*i)%5000
   if z<zcam+14:continue
   f=964/(z-zcam)
   stroke(c,W if i%4 else '85ffec',P(x,z+49),P(x+4,z),min(12,2*f),.21,.73)
   if i%3:stroke(c,'0d2f39',P(x+10,z),P(x+41,z+6),1.2*f,.33,.5)
  for j in range(25,-1,-1):
   z=227*j+67;k=(-1)**j
   if z<zcam+17:continue
   x=k*(196+124*sin(j*.7)**2)
   s=964/(z-zcam)
   xx,yy=P(x,z)
   if not -522<xx<2112:continue
   h=132+119*cos(8.3*j)**2
   pts=[P(x+k*dx,z+dz,h*r) for dx,dz,r in [(-89,27,0),(-45,6,.32),(-33,2,.3),(-18,-12,.83),(3,1,1),(21,3,.51),(35,0,.64),(91,14,0)]]
   poly(c,'12333d',pts);line(c,'ffe2a6',min(6,1+s),pts[:5])
   for i in range(10):
    l=x+k*(i*9-47)
    poly(c,'1a5155' if i%2 else '427576',[P(l,z),P(l+8*k,z-4,h*(.47+.22*cos(i*4))),P(l+15*k,z)])
   for i in range(3):line(c,W,1.8,[P(x-91,z-i*9),P(x,z-28-i*12),P(x+89,z-i*9)])
   if j%2 and s<5:swell(c,xx,yy,.43*s,t,j)
  for i in range(4):swell(c,(-217+p*-431+864*i)%3397-713,horizon+91+43*sin(p*3+i),.75,t,i)
  for i in range(3):swell(c,(p*-884+1350*i)%4050-1152,867+175*fall,1.37,t,i,True)

def burst(c,t):
 u=lin(t,HIT,15.77);x=836;y=619
 halo(c,x,y,226+420*u,LIGHT,.76*(1-u))
 for j in range(6):
  with at(c,x,y,1,0,.134):
   c.arc(0,0,8+(993-j*107)*u,0,TAU)
   tint(c,W if j%2 else '84ddc9',1-u*.74);c.set_line_width(10-j);c.stroke()
 for k in (-1,1):
  with at(c,x,y,k,0,1):
   for j in range(4):
    h=(576-j*97)*4*u*(1-.91*u)
    w=(324+j*116)*u
    crest=[(-1,0),(w*.47,-.13*h,w*.68,-.93*h,w,-h),(w*.71,-.36*h,w*1.18,-.19*h,w*1.53,-.25*h),(w*1.74,-.03*h),(w*.4,81*u)]
    poly(c,('2c7b83','358f93','69b9a3','194a53')[j],crest)
    line(c,'f9eda9',7,crest[:3])
   for i in range(83):
    v=u*(.75+.29*sin(41*i))
    w=61+821*abs(cos(i*3.31));h=153+432*abs(sin(i*3.17))
    def point(r):return r*w,-4*h*r*(1-.85*r)+23*sin(i*81)
    stroke(c,LIGHT if i%2 else 'acf3db',point(v),point(max(0,v-.05)),3+9*sin(i*17)**2,.1,.93)

def crossing(c,t):
 r=max(0,(t-DROP)/(HIT-DROP));fall=S(r)
 ocean(c,t,fall)
 root,elbow,wrist,fan=g=span(t,True)
 stone=(137+71*r,-10+13*r+245*r*r)
 # Ride the outer primaries, trace the wrist and shoulder, then follow the bill.
 focus=vec(root,vec(fan[3][1],wrist,.20),S(t,12.59,13.15))
 focus=vec(focus,wrist,S(t,13.09,13.60))
 focus=vec(focus,root,S(t,13.45,13.96))
 focus=vec(focus,(84,-34),S(t,13.8,14.29))
 focus=vec(focus,stone,S(t,14.16,14.55))
 mag=.44+1.91*S(t,12.42,13.22)+1.66*S(t,13.15,13.83)+4.8*S(t,13.92,14.56)+3.7*bell(t-15.06,.168)-1.5*fall
 mag+=2.17*bell(t-13.42,.332)
 px=1046-599*S(t,12.38,13.12)+362*S(t,13.14,13.95)+152*S(t,14.09,14.55)-125*fall
 px+=195*bell(t-13.24,.284)
 py=324+166*S(t,12.39,12.90)-167*S(t,12.86,13.32)+139*S(t,13.31,13.97)-64*S(t,13.96,14.48)+162*min(1,r)**3
 bank=.192*sin((t-12.4)*4.6)*(1-S(t,13.67,14.55))
 with at(c,px,py,mag,bank):
  c.translate(-focus[0],-focus[1])
  if r<1.2:
   wing(c,span(t,False),False)
   body(c,t)
   wing(c,g,True)
  if r<1.12:
   if r>.66:
    c.save()
    c.rectangle(stone[0]-91,stone[1]-228,182,228+(619-py)/mag-352*max(0,r-1))
    c.clip()
   pebble(c,*stone,r*TAU)
   if r>.66:c.restore()
 if t>=HIT:burst(c,t)
 for i in range(82):
  x=(i*967-t*1733)%2041-102;y=(i*813+t*841)%1087-138
  stroke(c,W,(x,y),(x+88-66*fall,y-25-59*fall),1.42,.2,.35)
