from ink import *
from verses import mother
def glint(c,x,y,r,col='ffda8c'):
 with at(c,x,y,r,-.18):
  for j in range(4):
   a=j*pi/2;z=1 if j%2 else .45
   stroke(c,col,(0,0),(z*cos(a),z*sin(a)),.047,0,.9)
  oval(c,W,0,0,.069)
def facepoint(n,x,y):
 t=n/30;u=(n-92)/94
 v=S(u,.225,.8)
 a=.207+.175*v+.011*sin(t*4)
 z=1.89+.27*v
 return 367+48*v+z*(x*cos(a)-y*sin(a)),305-27*v+5*sin(4*t)+z*(x*sin(a)+y*cos(a))
def vigil(c,n,big):
 if n<121:mother(c,n);return
 u=S(n,135,168);v=S(n,148,168);m=S(n,128,151)
 px,py=facepoint(n,66.+19*v,-15+62*v)
 height=1+.54*u+(1.63*u**2 if big else 0)
 with at(c,L(px,803,u),L(py,435,u),height):
  c.translate(-px,-py)
  mother(c,n)
  if m>.001:
   with at(c,px,py,m*(1+.42*v),-.14):
    poly(c,'b06e42',[(0,-11),(-8,-1,-7,6,0,7),(6,6,7,-2,0,-11)])
    poly(c,'ffefb2',[(0,-11),(-6,0,-6,4,-1,6),(3,5,6,-1,0,-11)])
    stroke(c,W,(-2,2),(1,-5),2.6)
   glint(c,px,py,2+bell(n-147,3)*22+bell(n-165,4)*17,'fff8da')
def fall(c,n,big):
 # A single impact on a held, dark water plane. The downstream reflection becomes the canal.
 t=lin(n,169,176);u=lin(n,176,186);v=S(n,176,185);now=n/30
 x,y=800,482
 box(c,grad(0,0,0,900,'061622','184047','102e37','061723'),0,0,1600,900)
 glow=cairo.RadialGradient(x,y,34,x,y,609)
 glow.add_color_stop_rgba(0,1,.65,.16,.32);glow.add_color_stop_rgba(.42,.49,.71,.62,.075);glow.add_color_stop_rgba(1,0,.28,.4,0)
 box(c,glow,0,0,1600,900)
 rng=random.Random(273)
 for i in range(740):
  px=rng.uniform(-80,1650)
  py=rng.uniform(0,920)
  off=sin(7*now+i)
  stroke(c,'78998d',(px+14*off,py),(px+144*off,py+.5),.8+abs(off),.12,.09+.18*abs(off))
 for j in range(210):
  yy=rng.uniform(-600,680)
  w=2.65+.27*abs(yy)
  xx=x+rng.uniform(-w,w)+34*sin(yy/39+now)
  stroke(c,'ffe29c',(xx,yy+y),(xx+48*sin(j+now),yy+y+1),1.3+.6*cos(j),.34,.16)
 if n<176:
  a=112+363*t*t
  with at(c,x,a,1-.63*t):
   poly(c,'60aaa3',[(0,-158),(-11,-68,-77,-12,-60,30),(-37,105,47,87,62,29),(74,-16,11,-53,0,-158)])
   poly(c,grad(0,-40,0,66,'d59243','ffeeaf','f6bf52'),[(0,-158),(-6,-69,-63,-14,-56,20),(-39,93,48,78,57,23),(69,-13,9,-62,0,-158)])
   poly(c,'d6752c',[(-4,-93),(-26,-29,-56,-11,-40,29),(-29,-3,0,-53,-4,-93)])
   oval(c,'fffde4',24,12,9,14)
   glint(c,34,28,89,W)
  oval(c,Y,x,y,11+11*t,3,.62)
  oval(c,'fbd08e',x,y+(y-a)*.53,9+15*t,13,.34)
 else:
  with at(c,x,y):
   for j in range(8):
    q=lin(n,175.9+j*.74,187)
    if q<=0:continue
    r=7+1100*q**.75
    h=r*(.18+v*.73)
    with at(c,0,0,r,0,h):
     c.arc(0,0,1,0,TAU);tint(c,Y if j%3 else W,(1-q)*.89);c.set_line_width((2.6+j%3*2.)/r);c.stroke()
   for j in range(105):
    a=rng.random()*TAU
    dist=rng.uniform(68,783)*u
    dx=dist*cos(a);dy=dist*sin(a)*.32-4*u*(1-u)*rng.uniform(13,340)
    stroke(c,Y,(dx,dy),(dx*.85,dy+28*u),1+rng.random()*6,0,1-v)
   # The bright stripe rotates with the first aerial frame.
   with at(c,0,0,1,-.65):
    d=v**2*(52 if big else 125)
    for w,al in ((2,.09),(1.28,.15),(1,.65)):
     box(c,Y,-d*w,-1300,2*d*w,2600,al)
    stroke(c,W,(0,0),(0,-1500*v),d*.9,.29,v)
    stroke(c,W,(0,0),(0,1500*v),d*.9,.29,v)
   glint(c,0,0,22+200*bell(n-177,1.6),W)
def memory(c,n,big=True):
 if n<169:vigil(c,n,big)
 else:fall(c,n,big)
def goldleaf(c,n,atframe,amt=168,size=1,seed=70):
 # Eject fragments along a cone. Velocity and gravitational acceleration are shared by each shard.
 r=random.Random(seed)
 for i in range(amt):
  theta=r.uniform(0,TAU);s=r.uniform(.18,1.28);sz=r.uniform(1,13)*size
  u=(n-atframe-r.uniform(-1,4))/30
  if not 0<u<.87:continue
  x=800+cos(theta)*s*(99+2304*u);y=418+sin(theta)*s*(37+1124*u)-580*u+1340*u*u
  a=theta+u*(3+i%13);z=sz*(1-.75*u)
  with at(c,x,y,z,a):
   poly(c,(Y,W,A,'fa7d31',K)[i%5],[(-1,.3),(.39,-.5),(1,-.19),(.41,.29)],1-S(u,.41,.8))
   stroke(c,Y,(0,0),(-2.8,0),.12,0,.43)
