"""The first light. Three rock planes give way to a sky supported on two open palms."""
from ink import *
from pull import joint
from origin_dawn import halo
NIGHT='08161a';BRONZE='9d4823';AMBER='f2a039';GOLD='ffd064';LIGHT='ffefa5'

def limb(c,A,B,r,rr):
 x,y=A;dx=B[0]-x;dy=B[1]-y
 with at(c,x,y,1,atan2(dy,dx)-pi/2):
  h=hypot(dx,dy)
  poly(c,NIGHT,[(-r,0),(-1.28*r,h*.3,-rr,h*.69,-rr,h),(rr,h),(rr,h*.69,1.27*r,h*.31,r,0)])
  oval(c,NIGHT,0,0,r)
  poly(c,'254144',[(-r,0),(-1.14*r,h*.42),(-rr,h),(-.29*rr,h),(-.14*r,h*.36),(-r*.5,-r*.57)])
  poly(c,'93411c',[(-r,0),(-1.06*r,h*.34),(-rr,h),(-rr*.76,h),(-.45*r,h*.22)])
  line(c,'f29232',5,[(-r,-3),(-1.16*r,h*.25,-rr*.97,h*.83,-rr,h)])
  line(c,BRONZE,4,[(r,-4),(r*1.21,h*.36,rr,h*.68,rr,h)])
  stroke(c,AMBER,(-.9*r,11),(-.58*rr,h*.79),4)
  stroke(c,'4c6559',(.58*r,6),(.36*rr,h*.48),7)

def titan(c,t,q,ceiling):
 shoulder=-386-104*q;hip=-187-68*q
 for side in (-1,1):
  with at(c,0,0,side,0,1):
   a=(128,shoulder);w=(299-31*q,ceiling+57)
   elbow=joint(a,w,187,162,1)
   limb(c,a,elbow,55,39);limb(c,elbow,w,45,24)
   with at(c,*w):
    poly(c,NIGHT,[(-23,14),(-42,-20),(-70,-37),(-77,-50),(-60,-50),(-22,-38),(-33,-57),(86,-60),(80,-43),(45,-22),(24,9)])
    for i in range(4):
     d=20+i*16
     line(c,NIGHT,12,[(10,-23),(d,-38),(d+8,-51),(d+26,-54)])
     stroke(c,'df7630',(d-9,-34),(d+16,-56),3.4)
    line(c,GOLD,3.2,[(-23,10),(-43,-23),(-80,-45),(-78,-50)])
    for i in range(3):line(c,BRONZE,4,[(-25,-4+6*i),(21,3+6*i)])
   # Bent knees straighten against the bedrock.
   ankle=(166+side*22,-22)
   knee=joint((52,hip),ankle,147,126,-1)
   limb(c,(52,hip),knee,58,37);limb(c,knee,ankle,48,25)
   with at(c,*ankle):
    poly(c,NIGHT,[(-28,4),(-20,-23),(20,-19),(32,-8),(73,7),(77,24),(-41,27)])
    stroke(c,AMBER,(22,-15),(71,8),6)
   # Paired scapulae and a broken bronze collar, viewed from below.
   with at(c,0,shoulder):
    poly(c,NIGHT,[(-7,-84),(43,-76),(55,-46),(157,-45),(199,-27),(159,68),(104,131),(89,244),(-12,233)])
    poly(c,'26413f',[(45,-54),(115,-39),(166,-52),(121,30),(36,75),(12,52)])
    poly(c,'6c3222',[(49,-42),(151,-47),(129,-22),(26,9)])
    line(c,AMBER,5,[(52,-48),(105,-36),(158,-50),(186,-27)])
    poly(c,'3b5047',[(20,103),(133,38),(78,120),(84,198),(31,174)])
    for j in range(5):
     stroke(c,'ce6928' if j%2 else '987038',(124-j*7,76+j*17),(59,125+j*12),6,.12)
    for j in range(3):
     line(c,'b97732',3-j*.6,[(22,41+j*9),(93,7+j*9),(155,-8+j*6)])
   with at(c,0,hip):
    poly(c,'1f2d2b',[(-5,-48),(94,-59),(103,-16),(169,89+9*side),(111,69),(99,108),(51,86),(29,135),(-7,124)])
    poly(c,'603422',[(3,-17),(95,-47),(167,86),(82,53),(109,76),(39,46)])
    for j in range(11):
     x=12+j*9
     stroke(c,NIGHT,(x,3-j*3),(x*1.63+17*cos(t*6+j),70+11*sin(j*36)),14)
    for j in range(4):line(c,AMBER if j==1 else BRONZE,6,[(-3,-37+j*7),(98,-65+j*7)])
    for j in range(6):oval(c,GOLD,11+j*16,-30-j*4,2.6)
 # The mane trails the thrust, with a few incised highlights.
 with at(c,0,shoulder-86,1,-.17+.28*q):
  oval(c,BRONZE,1,0,51,63);oval(c,NIGHT,0,3,49,61)
  for i in range(16):
   a=24*sin(i*9.73)
   d=123+73*cos(i*41)+87*q
   pts=[(26-i*3,-39+4*i),(-61,-54+i*5,-22+a,42,-128-a,59+i*5),(-186,51+a,-d,134+39*sin(t*4+i*.33),-d-56,117+61*sin(t*4+i*.28))]
   line(c,NIGHT,16,pts)
   line(c,'7f3920' if i%3 else 'd18a3f',1.9,pts,.71)
  poly(c,NIGHT,[(-44,-18),(-22,-58),(16,-57),(48,-31),(42,4),(57,19),(42,22),(34,54),(14,65),(-7,55)])
  line(c,AMBER,4,[(-16,-57),(23,-57),(47,-26),(43,3),(56,17),(44,21)])
  for i in range(5):stroke(c,'573423',(-21+6*i,-39),(-53+7*i,46),5)

def scroll(c,x,y,r,angle,depth,light):
 with at(c,x,y,r,angle):
  ink=blend(('934a24','6b3825','42251d')[depth],('ffdf72','ffbd32','d57119')[depth],light)
  shade=blend(('5d2b21','382526','1d2726')[depth],('e38a24','dc6819','a63e14')[depth],light)
  rim=blend('d97925','fff3ae',light)
  # Ruyi outlines, with two volutes turning against the flow.
  edge=[(-211,63),(-164,49,-151,3,-97,5),(-116,-29,-73,-61,-41,-46),(-15,-124,96,-103,89,-37),(151,-41,150,37,199,48),(258,67)]
  poly(c,shade,edge+[(193,75,199,102,175,137),(125,218,77,152,45,170),(-27,229,-88,185,-102,137),(-155,158,-201,112,-211,63)])
  poly(c,ink,edge+[(126,69),(66,77,77,102,35,102),(-26,102,-56,49,-129,81),(-189,107,-194,90,-211,63)])
  line(c,rim,3.3,edge)
  for i in range(3):
   line(c,rim,1.3,[(-175+i*8,77+i*9),(-68,-1+i*14,-13,135+i*12,92,72+i*14),(146,55+i*14,179,83+i*10,233,87+i*8)],.77)
  with at(c,18,-20):
   for j in range(2):
    a,b,s=(0,0,1) if not j else (-82,9,-.46)
    with at(c,a,b,s,0,abs(s)):
     p=[(-114,30),(-57,28,-80,-73,3,-72),(91,-78,99,37,26,36),(-39,37,-32,-43,17,-43),(57,-44,54,5,27,6),(7,7,9,-14,21,-13)]
     line(c,shade,10,p);line(c,rim,3,p)
  stroke(c,rim,(101,29),(219,62),4)

def shelf(c,t,ceiling,blast):
 # Continuous contact at the palms until the capstone separates.
 for side in (-1,1):
  with at(c,side*504*blast,ceiling-647*blast,side,.16*blast,1):
   pts=[(-5,0),(48,-15),(127,7),(197,-3),(228,-1),(376,-1)]
   for j in range(11):pts.append((419+130*j,51*sin(j*9+side)+11*j))
   poly(c,NIGHT,pts+[(2177,-1378),(-6,-1635)])
   line(c,'d84b1d',16,pts);line(c,GOLD,5,pts)
   for j in range(8):
    x=28+j*178
    p=[(x,-19-17*cos(j*6)),(x+64,-135),(x+52,-194),(x+189,-449),(x+151,-281),(x+191,-102),(x+128,-49)]
    poly(c,'163130' if j%3 else '35251e',p)
    line(c,BRONZE,4,p[:5])
    line(c,GOLD,2.7,[(x+53,-19),(x+116,-190),(x+197,-257)],.69)
   line(c,'de6525',7,[(-2,-2),(31,-154),(-2,-211),(61,-384),(84,-563)])

def canyon(c,t,q,blast):
 for j in range(3):
  rush=S(t,3.71-.318*j,4.12-.329*j)
  shift=(167+165*j)+(244+51*j)*q+288*S(t,3.2,3.78)+(125+964*j)*rush+805*blast
  if shift>1174:continue
  for k in (-1,1):
   with at(c,800+k*(shift+31*sin(j*26+3*k)),428+88*k*rush,k*(1+.45*rush),k*(.055-.132*rush),1+.55*rush):
    edge=[(113,-749),(34,-474),(-39,-291),(8,-147),(-77,-51),(3,11),(-97,153),(-43,217),(-168,391),(-285,694)]
    edge=[(x+33*sin(i*53+22*j+1.7*k),y+26*cos(i*93+k)) for i,(x,y) in enumerate(edge)]
    inner=[(x+69+46*sin(i*741+k*j),y+35) for i,(x,y) in enumerate(edge)]
    poly(c,('65301e','153033',NIGHT)[j],edge+[(1203,976),(1313,-781)])
    poly(c,('c1501b','793420','462e1f')[j],edge+inner[::-1])
    line(c,GOLD,7-j*2,edge);line(c,'de6e2e',4,inner)
    for i,(x,y) in enumerate(inner):
     line(c,BRONZE,5,[(x,y),(x+164,y-173),(x+117,y-201),(x+295,y-423)],.8)
     for n in range(6):stroke(c,'ce7838',(x+13*n,y),(x+262+10*n,y-336),4,.17,.59)

def split(c,t):
 drive=S(t,3.08,3.81)
 launch=S(t,4.128,4.468)
 q=.31*S(t,3.18,3.79)-.27*S(t,3.79,4.12)+.96*launch
 blast=S(t,4.24,4.59);after=S(t,4.55,4.937)
 ceiling=-588-269*q
 light=S(t,4.115,4.456)
 brace=bell(t-4.107,.164)
 z=.52+.49*drive-.146*blast+.26*after-.092*brace
 y=649+122*drive+67*launch+139*after+36*brace
 cx=800+49*sin(pi*drive)+7*sin(t*111)*bell(t-4.26,.105)-83*after
 box(c,grad(0,0,0,920,blend('163538','e28319',light),blend('ff9d28','ffed90',light),blend('ae3221','db6524',light)),0,0,1600,900)
 halo(c,cx,385,537+190*light,'ffed99',.87)
 # Molten quartz breaks into golden waterfalls, flowing behind the body.
 for i in range(93):
  s=1 if i%2 else -1
  x=800+s*(114+64*(i%7)+54*sin(i*23)+29*light)
  y0=(i*763+t*(170+219*(i%6)))%1821-733
  stroke(c,'fff5ab' if i%3 else 'f58916',(x,y0),(x-11,y0+183+i*15%471),1+7*(i%6),.13,.17+.39*light)
 for k in (-1,1):
  with at(c,800,0,k,0,1):
   for j in range(3):
    for i in range(5):
     wave=S(t,4.144+.019*i+.041*j,4.42+.024*i+.053*j)
     x=92+169*i+82*j+wave*(59+136*j)
     yy=581+113*j-77*i-197*wave+66*sin(i*17+4*t+61*j+k)
     scroll(c,x,yy,.71+.22*j+.41*wave+.21*sin(i*73+j),-.36-.087*j,j,light)
   # High cloud crest curling back over the vault.
   if light>0:
    for j in range(4):
     m=S(t,4.17+.02*j,4.46+.04*j)
     if m>.01:
      with at(c,311+154*j+171*m,-310+451*m-46*j,1,.19+.23*j,-1):
       scroll(c,0,0,.8+.82*m,0,j%2,light)
 # Two halves of a bronze nimbus rise behind the giant's head.
 with at(c,cx,y+z*(-470-103*q),.71+.58*drive+.86*launch):
  for i in range(7):
   r=118+i*13
   c.arc(0,0,r,-2.99-.12*i,-.06+.12*i)
   tint(c,'fff9be' if i%3 else 'e69119',.76);c.set_line_width(1.5 if i%3 else 4);c.stroke()
  for i in range(26):
   with at(c,0,0,1,-1.64+.132*i+.23*launch):
    line(c,'f29426',2,[(-9,-175),(-8,-193),(8,-192),(8,-182),(1,-182),(1,-186)])
 with at(c,cx,y,z,-.079*(1-drive)+.039*after):
  shelf(c,t,ceiling,blast)
  base=[(-1301,151),(-761,51),(-354,46),(-310,18),(-97,1),(45,13),(204,-4),(328,23),(519,53),(1209,134)]
  poly(c,NIGHT,base+[(1411,807),(-1553,841)])
  line(c,GOLD,6,base)
  for i in range(43):
   xx=-685+i*34+19*cos(i*23)
   yy=47+abs(xx)*.1+16*cos(i*591)
   poly(c,'4c291d' if i%3 else '2d3129',[(xx-8,yy),(xx+51,yy-36),(xx*.78,179),(xx*.62,444)])
   stroke(c,BRONZE,(xx,yy),(xx*.69,354+116*cos(i*7)),7+3*cos(i*6))
  titan(c,t,q,ceiling)
 canyon(c,t,q,blast)
 # Eject a few massive fragments first; their small splinters follow the same motion.
 for i in range(121):
  v=lin(t,4.122+.21*(i%11)/10,4.72+.09*sin(i*61))
  if not 0<v<1:continue
  dr=1 if i%2 else -1
  x=800+dr*(81+213*sin(i*31)**2+v*(417+1441*sin(i*7)**2))
  y0=352+221*cos(i*13)+v*(988*cos(i*47)-192)+163*v*v
  if x< -149 or x>1770:continue
  r=(28+66*v if i%11==0 else 3+12*v)*S(v,0,.19)*(1-S(v,.87,1))
  if r<.27:continue
  with at(c,x,y0,r,i+dr*v*4):
   poly(c,NIGHT,[(-.8,-1),(.4,-.59),(.9,-.3),(.64,.42),(.03,.68),(-.48,1.26),(-1,.16)])
   poly(c,'ba5120',[(-.8,-1),(.4,-.59),(.9,-.3),(-.17,-.19),(-.48,1.26)])
   poly(c,'25413c',[(-.17,-.19),(.9,-.3),(.64,.42),(.11,.21)])
   line(c,GOLD,.06,[(-.8,-1),(.4,-.59),(.9,-.3)])
 if launch>0:
  for side in (-1,1):
   with at(c,800,0,side,0,1):
    for i in range(4):
     wave=S(t,4.19+.053*i,4.46+.071*i)
     scroll(c,178+i*203+138*wave,1196-339*wave-i*68+36*sin(i*42+t*6+side),1.23+.39*wave,-.27+.06*i,1+i%2,light)
   # The second swell runs past the lens after the hands have released the sky.
   with at(c,800,0,side,0,1):
    run=S(t,4.42,4.991)
    scroll(c,567+252*run,1264-792*run,1.33+1.44*run,-.67+.45*run,side%2,light)
    for j in range(27):
     v=lin(t,4.26+j*.011,4.81+j*.011)
     if not 0<v<1:continue
     x=214+v*(321+580*abs(sin(j*271)))
     yy=775-v*(329+904*abs(sin(j*37)))
     stroke(c,LIGHT,(x,yy),(x-19*v,yy+56*v),2+(j%5)*1.7,.02,.83)
 if t>4.28:
  # The closest crest passes behind the lens, disclosing the second one.
  for side in (-1,1):
   with at(c,800,0,side,0,1):
    q=lin(t,4.28,4.89)
    with at(c):
     d=1/(1.14-.965*q)
     scroll(c,360+359*d+700*S(q,.58,1),1321-1179*q+79*side,.28+2.35*d,-.42+.36*q,1,1)
 flecks(c,t,141,0,21)
