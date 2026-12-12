"""Low tracking pass along a wet road, and two complementary views over the board."""
from ink import *
from writing import letters
from empires_ridge import gallop
from empires_duel import duel
from empires_night import storm,hedge

def chase(c,t,a):
 storm(c,t,a)
 # Truck beside the leading horse, then catch the spray right at hoof level.
 low=S(a,.03,.34)*(1-S(a,.37,.57))
 fly=S(a,.5,.89)
 track=4821*a+837*S(a,.43,.79)
 alt=104-87*low+21*fly
 zhorse=696-481*S(a,.01,.39)+293*S(a,.34,.61)-67*S(a,.7,.98)
 pan=-.17+.36*S(a,.26,.67)-.24*S(a,.77,1)
 base=505+114*low-90*fly
 def P(x,z,e=0):
  x=x-track
  dep=max(39,z*cos(pan)+x*sin(pan))
  return 800+966*(x*cos(pan)-z*sin(pan))/dep,base+966*(alt-e)/dep,966/dep
 def pt(*arg):return P(*arg)[:2]
 box(c,grad(0,base,0,951,'517172','172933','101c24'),-50,base,1700,940)
 for i in range(21):
  z=50+i*i*6
  line(c,'dfb673',1.3,[pt(track-1.6*z,z),pt(track+1.6*z,z)],.41)
 for i in range(198):
  z=43+(i*113%190)**1.39
  x=track+((i*87.21-track+z*1.33)%(2.66*z))-z*1.33
  stroke(c,'a8d9d3',pt(x,z),pt(x-28-64*sin(i)**2,z+4),1+133/z,.12,.53)
 for i in range(16):
  z=782+327*cos(i*1.55)**2
  x,y,s=P((221*i+361*a)%3100+track-1550,z)
  if -230<x<1860:gallop(c,t+.15*i,x,y,.51*s,True,True)
 y=base+alt*966/zhorse
 s=966/zhorse
 x=447+331*S(a,.01,.31)-214*S(a,.5,.61)+717*S(a,.66,1)
 oval(c,'f3c677',x,y,174*s,7*s,.51)
 gallop(c,t,x,y,s,True)
 for i in range(174):
  u=(t*2.77+i*.738)%1
  d=74 if i%2 else -71
  xx=x+s*(d-267*u+52*cos(i*8))
  yy=y-s*(4*u*(1-u)*(14+44*sin(i*9)**2)-12*u)
  stroke(c,'d7e6c1' if i%3 else Y,(xx,yy),(xx+11*s,yy+(1-2*u)*8*s),s*(.9+i%3),.2,.92*(1-u))
 # Another mount wipes the lens as we pull above the saddle.
 if .39<a<.68:
  gallop(c,t+.16,2760-4030*lin(a,.39,.68),1090,5.49,False,True)
 for j in range(48):
  x=(j*173-track*3)%2231-192;y=(j*231+1091*a)%1110-31
  stroke(c,W,(x,y),(x-236,y+137),2.9,0,.59)
 if a>.85:
  v=S(a,.88,1)
  for i in range(77):
   x=i*23-111
   y=941-(957+218*cos(i*11)+93*sin(i))*v
   stroke(c,'c2e6cd',(x,987),(x-383*v,y),64+32*cos(i),.04,.74*v)
   oval(c,W,x-383*v,y,3+i%6,7+i%13,.77*v)
  box(c,'cbe3cd',0,0,1600,900,.21*v)

def across(c,t,q):
 # Shot and reverse shot. Inside the encampment, foreground shoulder and sleeve
 # are a separate depth layer, with the gaze pointed across the line of pieces.
 reverse=q>.751
 sign=-1 if reverse else 1
 h=lin(q,.751 if reverse else 0,1.55 if reverse else .751)
 hedge(c,t,q)
 horizon=328-66*h
 box(c,grad(0,horizon,0,961,'d5a159','6c382c','211a23'),0,horizon,1600,1001)
 def P(x,z):
  z=max(z,50);return 800+sign*(x+102*h)*994/z,horizon+127000/z
 for i in range(-16,17):
  line(c,'e1ac5d',2.4,[P(71*i,50),P(71*i,3160)],.8)
 for j in range(22,1,-1):
  z=j*72-97*h
  if z<95:continue
  line(c,Y,2,[P(-2000,z),P(2000,z)])
  if j%2==0:
   for i in (-4,-2,2,4):
    x,y=P(i*71,z);s=842/z
    if -192<x<1792:
     oval(c,D,x,y,20*s,12*s)
     oval(c,'81382b' if i>0 else '224644',x,y-9*s,20*s,11*s)
     line(c,Y,1.2*s,[(x-16*s,y-6*s),(x-4*s,y-2*s),(x+14*s,y-5*s)])
 e=.9+.42*h
 x=800+sign*(234+74*h);y=650+101*h
 oval(c,D,x,y,196,17,.57)
 duel(c,t,x,y,2*e,reverse,.15+.6*h)
 z=4.51+1.13*h
 duel(c,t,801-sign*(721+189*h),782+96*h+z*121,z,not reverse,.33*h)

def fall(c,t,v,u):
 # The two tiled banks actually drop under the camera, closing on a skiff.
 from mountains import skiff
 h=279-238*v
 pitch=.115+.56*sin(u*pi)-.099*v
 a,b=sin(pitch),cos(pitch);travel=1890*u
 def P(x,z,e=0):
  r=z-travel
  dep=max(17,b*r+a*(h-e))
  return 800+909*(x-54*sin(u*TAU))/dep,449+909*(b*(h-e)-r*a)/dep
 with at(c,800,450,1,-.28*sin(pi*u)):
  c.translate(-800,-450)
  y=P(0,6200)[1]
  box(c,grad(0,y,0,1045,'fddc8f','ac3921','6b1d18'),-220,y,2040,1610-y)
  for k in (-1,1):
   for j in range(39,-1,-1):
    z=j*147
    if z<travel-180:break
    width=148+.08*(z-travel)+24*sin(.006*z)
    l=width*k;r=k*(width+1270)
    m=k*(148+.08*(z+147-travel)+24*sin(.006*(z+147)))
    poly(c,'1e4345' if k<0 else '713025',[P(l,z),P(r,z),P(r+m-l,z+147),P(m,z+147)])
    line(c,Y,2,[P(m,z+147),P(l,z),P(r,z)])
    for i in range(4):
     x=l+k*152*(i+1)
     line(c,Y,1.6,[P(x,z),P(x+m-l,z+147)])
    if z-travel>62 and j%2:
     x,y=P(l+41*k,z)
     scale=857/(z-travel)
     if -344<x<1900:
      oval(c,D,x,y,28*scale,13*scale)
      oval(c,'a14425' if k>0 else '306658',x,y-11*scale,27*scale,13*scale)
      stroke(c,W,(x-23*scale,y-9*scale),(x+26*scale,y-12*scale),2.4)
  for j in range(279):
   z=j*13
   if z<travel+39:continue
   x=143*sin(j*7)
   stroke(c,W,P(x,z),P(x+9*cos(j),z+128),1.7+j%4,.21,.63)
  x,y=P(181,2216)
  skiff(c,t,x,y+149*v**5,80+672*v**4)
  for x in (-1,1):
   duel(c,t,800+x*(695+1471*v),902+761*v,2.76+2.4*v,x<0,.94)
