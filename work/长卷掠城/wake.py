"""A low flight just above the wave line and through the fleet; mast, sail, then coastline."""
from ink import *
def coins(c,t,q):
 # A falling copper blocks the camera, replacing the red silk wipe.
 from tide import cash
 p=S(q,2.18,3.14)
 if p>.001:
  for i in range(7):
   a=1.19*i
   u=S(q,2.06+.065*i,3.15)
   x=800+975*cos(a)+135*u
   y=-182+u*1403
   cash(c,x,y,46+117*u,.73*t+i,cos(3*t+i))
  cash(c,1592-701*p,1107-619*p,100+551*p**4,-2.2+1.44*p,sin(p*1.3))
def cutwater(c,t,u):
 # Stay at water level as the bow races past. Subsequent ships pass on the other side.
 from tide import junk
 from swift import surge
 k=S(u,0,1.59);climb=S(u,1.21,2.51)
 fx=749+76*sin(u*3.3);sy=487-99*climb
 cam=-5+u*4.1+2.05*k
 h=.63+.39*sin(u*5)+4.11*climb
 ref=1.87-2.12*k+.51*climb
 def vp(x,y,z):return (fx+894*(x-ref)/z,sy+894*(h-y)/z)
 # Wave crests travel across the camera and occupy the lower frame between pitches.
 for j in range(36,-1,-1):
  d=1.45+j*1.71-cam
  if d<.22:continue
  def edge(i):return .12*sin(.81*i+j*1.85+t*4.4)+.066*cos(i*.42+j*23-u*1.8)
  pts=[vp((i-15)*d*.084+ref,edge(i),d) for i in range(31)]
  poly(c,('1b3d43','12434f','31565d')[j%3],pts+[(2394,1671),(-612,1671)])
  line(c,'dea65d' if j%3 else W,.56+11/d,pts,.92)
  for i in range(1,27,5):
   stroke(c,'e8cf8f',pts[i],(pts[i+3][0],pts[i+3][1]+10/d),.78+15/d,0,.68)
  if j in (1,3,5,7,9,10,13,15,17,21,26,31):
   side=1 if j in (1,5,9,13,17,21,26) else -1
   xx=side*(5.19+1.74*cos(j))-1.61*(u-1.2)
   x,y=vp(xx,.07+.11*sin(t*3+j),d)
   z=11.87/d
   if -339*z<x<1630+367*z:
    junk(c,t*.89+j,x,y,z,-.072+.083*cos(4*t+11*j))
    if d<14:surge(c,t,x+272*z,y-69*z,.49*z,t)
 for i in range(49):
  d=((.5*u+17.2*i)%1)**1.95
  x=fx+(2*(i%2)-1)*(121+1094*d)*(.4+abs(sin(i*83)))
  y=sy+84+478*d+71*cos(i*17)
  stroke(c,'ffeab8',(x,y),(x+91*d,y+31*d),.81+7*d,0,.63)
 if u<1.78:
  # Seen from below a projecting timber. The camera overtakes it and lifts clear.
  slide=S(u,.29,1.71);x=391-1300*slide
  with at(c,x,817+51*sin(5*t)+460*slide,1.21,-.09+.11*cos(5*t)):
   poly(c,'241e21',[(-631,-137),(-225,-128),(616,77),(711,204),(-1200,411)])
   line(c,'9c4a2e',25,[(-629,-156),(-282,-135),(681,66)])
   line(c,'f9bc62',4,[(-629,-165),(-282,-146),(681,55)])
   for k in range(7):
    xx=-428+141*k;y=-93+xx*.21
    stroke(c,'271e1c',(xx,y+14),(xx-24,y-140),28,.84)
    stroke(c,'a34525',(xx+8,y-21),(xx-12,y-124),9)
   line(c,'1f1c1f',31,[(-741,-346),(636,-66)])
   line(c,'d08f50',8,[(-741,-359),(636,-79)])
   line(c,'281c19',7,[(218,26),(-371,-951)])
   line(c,'241e21',7,[(110,36),(1244,-990)])
   for k in range(5):stroke(c,'e0a154',(135+k*7,-43),(164+k*7,34),5,.78)
  if .27<u<1.36:
   x=2118-3126*S(u,.27,1.36)
   with at(c,x,794,1,.08):
    box(c,'2b1b18',-91,-1362,187,1480)
    box(c,'7f3e27',-47,-1362,73,1480)
    for j in range(11):
     line(c,'e6a65a' if j%2 else 'b57244',11,[(-97,-453+11*j),(116,-473+11*j)])
def fanlight(c,t,a):
 # Lattice separates from the stage as we track across the box seats.
 z=1.42-S(a,0,1.41)*.26
 for k in range(6):
  x=-290+1131*k-608*S(a,-.06,.82)
  if x< -123 or x>1767:continue
  with at(c,x,450,z,.036*k):
   box(c,'1e191d',-15,-531,34,1180)
   box(c,'b87d39',-11,-534,3,1180)
   for j in range(8):
    y=j*109-397
    line(c,'563129',4,[(0,y),(-21,y+32),(0,y+65),(21,y+32),(0,y)])
