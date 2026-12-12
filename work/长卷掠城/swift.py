from ink import *
from mountains import *
from river import dive,low
from palace import tower
from refrain import goldleaf
def bank(c,t,tx,y,col,op,z,sd):
 # A scalloped edge above a denser, mobile cloud bank.
 rng=random.Random(sd)
 with at(c,tx,y,z):
  for j in range(9):
   x=(j*389)%3040-1450
   u=rng.uniform(-95,77)
   r=rng.uniform(88,175)
   with at(c,x,u,1):
    poly(c,col,[(-279,68),(-130,62,-166,-16,-74,-16),(-51,-r,147,-r+51,157,1),(224,-18,247,6,281,72)],op)
    for k in range(4):
     stroke(c,col,(115,73+k*6),(-248-41*k,73+k*6),6.5,0,op*.76)
    for k in range(3):
     yy=22+k*8
     line(c,Y,1.6,[(-44,yy),(-37,yy-r*.86,142,yy-r*.65,111,yy),(91,yy+21,47,yy+15,61,yy-16)],op*.43)
def surge(c,t,xx,base,z,q,shade='235251'):
 # The lip breaks in a sheet. Brighter filaments have shorter, faster arcs.
 with at(c,xx,base,z):
  rng=random.Random(72)
  v=sin(q*5.1)
  outline=[(-766,151),(-474,0,-243,102,-134,-106),(-122,-175,-19,-214-v*33,69,-145),(102,-119,112,-69,109,-59),(86,-94,65,-113,23,-106),(-68,-92,-14,59,341,85),(454,200)]
  poly(c,shade,outline)
  for i in range(11):
   a=i*6.5
   line(c,'67a899' if i%2 else 'eacb88',2.7,[(-492+8*i,127),(-161,40,-196+a,-41,21,-123+a*.19)],.62)
  line(c,'ffeea5',6,outline[:3])
  for j in range(114):
   u=(q*.86+rng.random())%1
   w=rng.uniform(88,411);ht=rng.uniform(37,221)
   x=4+u*w-94*sin(5*j)
   y=-127-4*u*(1-u)*ht+203*u*u
   v=rng.uniform(1.,5.3)
   stroke(c,W,(x,y),(x-11*u,y+5.1*(1-2*u)),v,.24,.96*(1-.7*u))
def swift(c,n):
 t=n/30
 if n<214:
  u=(n-186)/28
  dive(c,n,True)
  if u<.64:
   a=1-S(u,.22,.61)
   with at(c,800,450,1,-.65*(1-u)**1.9):
    for k in (-1,1):
     bank(c,t,-33+k*870*u, k*(248+1147*u*u), 'e6d09a' if k==1 else 'd6d8ad',.79*a,1.07+.78*u,81+k)
     bank(c,t,-18+k*1711*u, k*(481+2241*u*u),'2c5758',.91*a,1.67+u,46+k)
  if u>.52:birds(c,2*t,1307-(u-.52)*3390,271-342*(u-.52),.67+S(u,.5,1)*3,8,K,-1)
  return
 u=(n-214)/18
 sky(c,'164050','e0bd71','f49435')
 sun(c,1125-393*u,284,274,True,u*.05)
 clouds(c,t,-1216*u,203,1.31,'ffe0a1',.49)
 peaks(c,597,303*u,144,('447477','819c80','dbb465'),9,True)
 for j in range(16):
  xx=j*166-541*u
  with at(c,xx,559,.67+.29*sin(j*18)):
   poly(c,K,[(-170,17),(-93,-2),(0,-11),(173,5),(192,40),(-153,40)])
   line(c,K,10,[(-13,2),(-21,-51,24,-24,11,-104)])
   stroke(c,K,(-2,-41),(-52,-93),8)
   for b in range(43):
    h=sin(b*87)*86;d=85+35*cos(3*b);yy=-98+14*cos(b*17)
    line(c,['273528','415237','223c34'][b%3],3.5,[(0,-70),(h*.75,yy-53,h,yy,h+13*cos(8*t+b),yy+d*.79)])
    stroke(c,'676f3e',(h,yy),(h-9,yy+d*.57),4)
 water(c,t,827,568,930)
 for j in range(6):skiff(c,t,393*j-542*u+60,596+j%3*18,163-j%3*26,True)
 x=419+477*u+334*S(u,.54,1)
 y=670+123*u
 w=1196+545*u
 with at(c,x,y,1,-.039-.054*u):
  royal(c,t,0,0,w,True)
 begin=x+.33*w
 surge(c,t,begin,y-43,.42+.56*u,u)
 surge(c,t,180-698*u,920,1.38,u+.2,'102d37')
 surge(c,t,1700-1210*u,979,1.4+.4*u,u+.36,'163842')
 for j in range(190):
  v=(t*1.64+j*.78)%1
  xx=begin+v*(178*cos(81*j)-395)
  yy=y-43-4*v*(1-v)*(134+94*cos(j*23))
  oval(c,W,xx,yy,1.3+3.5*abs(sin(j)),1.6,.87*(1-v))
 birds(c,t,1450-u*1213,152,1.41,10)
