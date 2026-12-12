"""Street section through burnt timber, then a low view from inside the rubble."""
from capital_city import *

def flame(c,t,x,y,r):
 with at(c,x,y,r):
  for i in range(8):
   w=28+14*cos(i+11*t)
   h=89+51*cos(3*i+9*t)+15*sin(t*15+i)
   u=26*sin(i+6*t)
   with at(c,(i-3)*31,-6*cos(i),1):
    poly(c,'d83e16',[(-w,7),(-w*1.2,-h*.42,14,-h*.49,-7+u,-h),(w,-h*.56,w,-14,w,16)])
    poly(c,'ff9b28',[(-w*.66,3),(-w*.8,-h*.19,u*.67,-h*.39,5+u,-h*.68),(w*.7,-h*.22,w*.6,-16,w*.5,14)])
    stroke(c,W,(6,7),(u*.79,-h*.49),19)
 
def fragments(c,x,y,r,seed,sunlit):
 with at(c,x,y,r):
  for i in range(22):
   y0=7*sin(i*39)-24*abs(sin(i*7+seed))
   k=(i*81.31+seed)%167-87
   w=11+19*sin(i*37)**2
   with at(c,k,y0,1,.72*cos(i*6+seed)):
    col=('152326','293f44','16262e','392f26')[i%4]
    poly(c,col,[(-w,-2),(-w*.64,-11),(w,-8),(w*.85,12),(-w,15)])
    poly(c,'0b171d',[(-w,-2),(w,1),(w*.85,12),(-w,15)])
    stroke(c,'cb7942' if sunlit else '65787d',(-w*.67,-10),(w,-8),1.5,1)
    
@lru_cache(2)
def wall(seed):
 # Low eaves, earthen plaster and exposed framing timbers. The left wall
 # is rendered once in local coordinates and used at the two road edges.
 f=cairo.ImageSurface(cairo.FORMAT_ARGB32,1560,1296);c=cairo.Context(f)
 c.scale(1.3,1.3)
 rng=random.Random(718+seed)
 poly(c,'291f21',[(0,0),(971,398),(971,492),(0,904)])
 for j in range(9,-1,-1):
  a=1.0/(1+.47*j);b=1.0/(1+.47*(j+1))
  x=1171*(1-a);xx=1171*(1-b)
  y=464+391*a;yy=464+391*b
  roof=452-(461+rng.randint(-61,62))*a
  roof2=452-(461+rng.randint(-61,62))*b
  if j in (2+seed,6):
   roof+=163*a;roof2+=197*b
  poly(c,['24363a','664332','3b302d'][(j+seed)%3],[(x,y),(xx,yy),(xx,roof2),(x,roof)])
  for k in range(13):
   xr=L(x,xx,k/13)
   t=L(roof,roof2,k/13)
   end=L(y,yy,k/13)
   stroke(c,'1d2324',(xr,t),(xr,end),5*a,.95,.51)
   stroke(c,'c26c3c',(xr+5*a,t),(xr+5*a,end),2*a,.95,.46)
  # Uneven window bays.
  tint='984220' if j in (3,5,8) else '111d24'
  poly(c,tint,[(x+17*a,roof+56*a),(xx-19*b,roof2+56*b),(xx-19*b,yy-119*b),(x+17*a,y-119*a)])
  for k in range(10):
   q=.095+.088*k
   xx0=L(x,xx,q);s=L(a,b,q)
   stroke(c,'151d21',(xx0,L(roof,roof2,q)+46*s),(xx0,L(y,yy,q)-121*s),9*s,.98)
  for k in range(4):
   q=.35+.1*k
   stroke(c,'221a18',(x,L(y,roof,q)),(xx,L(yy,roof2,q)),10*a,.91)
  for k in range(13):
   h0=-38+5*k
   stroke(c,'0b1921' if k%2 else '4c4640',(x-45*a,roof+h0*a),(xx+33*b,roof2+h0*b),8*a,.83)
  poly(c,'101e20',[(x-38*a,roof),(x+36*a,roof-81*a),(xx+15*b,roof2-93*b),(xx+31*b,roof2)])
  for k in range(17):
   q=k/17
   u=L(x,xx,q);v=L(roof,roof2,q)
   stroke(c,'597071',(u,v),(u+34*a,v-65*a),2.6*a)
  line(c,'b46b40',3.1*a,[(x-43*a,roof),(xx+32*b,roof2)])
  for i in range(2):
   stroke(c,'0c191d',(x+i*9*a,roof-21*a),(x+(13+i*11)*a,y+11*a),24*a,1)
  stroke(c,'ab6336',(x+5*a,roof),(x+15*a,y),5*a,.61)
  if j in (1,3,5):
   stroke(c,'120f11',(x,y-29*a),(xx+118*b,roof2+43*b),33*a,.63)
   stroke(c,'a26b42',(x,y-35*a),(xx+113*b,roof2+39*b),3*a,1)
  for i in range(3):fragments(c,x+82*i*a,y-8*i*a,a,i+j,1)
 return f

def alley(c,t):
 u=S(t,147.42,150.38);v=S(t,150.38,154.98)
 x0=911-260*u+143*v
 light=1-.85*v
 box(c,grad(0,-65,0,762,'0c1d26',(.57,'91442b'),(.73,'ff9c4d'),'242326'),-31,-54,1671,1026)
 for i in range(6):
  x=x0+142*i-370
  h=255+78*sin(61*i)
  poly(c,'3c2926',[(x-134,516),(x-94,h+80),(x,h+41),(x+87,h+88),(x+118,524)])
  line(c,'b56339',3,[(x-108,h+80),(x,h+38),(x+104,h+94)])
  if i%2==0:flame(c,t,x,451,.84)
  for k in range(6):
   a=(.32*t+.176*k)%1
   oval(c,'2a2223',x-174*a+12*sin(t+k),346-318*a,32+88*a,39+73*a,.32*(1-a))
 box(c,grad(0,472,0,913,'c77442','50382d','0a1c24'),0,471,1600,503)
 for i in range(24):
  d=((i/24+.118*u+.04*v)%1)**2
  y=472+484*d
  stroke(c,'121b1d',(0,y),(1600,y),3+d*4,.7)
  stroke(c,'eac087',(0,y+6),(1600,y+6),.9,.94,.51)
  for j in (-3,-2,-1,0,1,2):
   x=x0+L(-22,256,d)*(j+(.52 if i%2 else .17))
   stroke(c,'271e1d',(x,y),(x+(x-x0)*.17,y+27*sqrt(d)),3,.7)
 halo(c,x0,387,363,'ff822e',.97*light)
 for side in (-1,1):
  sc=1+.16*u
  f=wall(int(side>0))
  with at(c,x0+side*(1036*sc+66+v*78),-19-138*u,-side*sc/1.3,0,sc/1.3):
   c.set_source_surface(f,0,0);c.rectangle(0,0,1560,1296);c.fill()
  xx=x0+side*(447+122*u)
  stroke(c,'0b161a',(xx+side*33,603),(xx-side*50,112),26,.8)
  stroke(c,'c68041',(xx+side*24,603),(xx-side*59,112),2,.8)
  if side>0:
   yy=213+31*v
   stroke(c,K,(xx+32,yy),(xx-211,yy+13),16,1)
   poly(c,'8a2816',[(xx-197,yy+10),(xx-68,yy+6),(xx-83,yy+187),(xx-87,yy+108),(xx-132,yy+177),(xx-153,yy+85),(xx-208,yy+212)])
   stroke(c,'e28a47',(xx-184,yy+18),(xx-197,yy+187),4)
   streamer(c,xx-104,yy+134,117,12,t,'8a2816',3,95)
  else:
   flame(c,t,xx-31,598,1.26)
   halo(c,xx-42,512,214,'e15a1d',.54*light)
  for k in range(2):fragments(c,xx+side*64*k,633+80*k,1.58+.63*k,3*k,1)
 for j in range(14):
  q=(.67*t+j*.167)%1
  x=1650*j%1600+132*cos(j*71)-46*q
  oval(c,'ec9439',x,682-611*q,3.1,a=.61)
 box(c,'071727',0,0,1600,900,.11+.52*v)
 
def rubble(c,t,a,b,d):
 # Floor-level view. The pavement tears and roots push through a single seam.
 box(c,grad(0,-7,0,941,'071b29','354348','1c2728'),-20,-23,1640,960)
 gl=.21+.53*b+.18*d
 halo(c,814,510,757,'f0a842',gl)
 for k in range(5):
  with at(c,-247+834*k+22*a,288-a*49,.78,-.11+.09*sin(k*65)):
   col='1c2c31' if k%2 else '19242a'
   poly(c,col,[(-820,-134),(-534,-70),(-456,-104),(-281,-99),(-199,-67),(-86,-4),(42,-28),(68,-57),(271,-32),(355,-106),(511,-124),(676,-155),(769,-77),(871,-66),(915,151),(-816,126)])
   for i in range(8):
    y=126-i*14
    stroke(c,'495459',(-815,y),(879,y-73),2.1,1,.46)
   for i in range(21):
    x=-674+62*i
    stroke(c,'495459',(x,123-(i%6)*17),(x,101-(i%6)*17),2.3,.99,.37)
 box(c,grad(0,369,0,894,'293940','243037','0c1b21'),-14,377,1638,574)
 for i in range(10):
  p=(i/10)**2
  y=377+p*581
  stroke(c,'071721',(0,y),(1600,y),2+5*p,1)
  stroke(c,'61726a',(0,y+7),(1600,y+7),2,.71)
  for j in range(-7,8):
   x=704+(135+186*p)*(j+.5*(i%2))
   stroke(c,'101e25',(x,y+7),(x+(x-704)*.15,y+7+123*sqrt(p)),7,1)
 for i in range(11):
  x=i*189-111+48*a
  r=.83+.85*sin(i*7.83)**2
  fragments(c,x,428+45*sin(9*i),r,i,0)
 for side in (-1,1):
  xx=800+side*(762+103*a)
  y=631+123*a
  fragments(c,xx-side*72,y,4.38,side,1)
  with at(c,xx,y,side,.34*side,1):
   if side<0:continue
   c.rectangle(-399,-192,541,211);c.clip()
   # Half a broken eave tile seen from below.
   oval(c,'122128',-113,13,171,168)
   for i in (162,144,131,89):
    c.arc(-113,13,i,0,TAU);tint(c,'657062',.56);c.set_line_width(4);c.stroke()
   for i in range(13):
    with at(c,-113,13,1,i*TAU/13):
     poly(c,'384847',[(0,0),(-24,65),(0,92),(19,65)])
 for j in range(38):
  xx=793+931*sin(j*57+t*.034);y=448+295*cos(j*43+t*.181)
  stroke(c,'aa9164',(xx,y),(xx+76*cos(j),y-2),2.2,.8,.28)
 if b>.01:halo(c,763,611,854,'f99318',.42*b)
