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

def fall(c,t,q,ford):
 from empires_jiang import survey,to_water
 lift=S(t,91.61,92.13)
 part=S(t,91.79,92.50)
 if t>=91.79:survey(c,t)
 # The two lacquer leaves separate on a straight symbolic seam. The
 # geography below them remains independent of the division on the board.
 if part<1:
  h=262-384*lift
  for side in (-1,1):
   with at(c,800+side*(1061*part),377,1+.18*part,side*.21*part):
    c.rectangle(-999 if side<0 else 0,-791,999,1628);c.clip()
    c.translate(-800,-377)
    hedge(c,t,q)
    box(c,grad(0,h,0,961,'d5a159','6c382c','211a23'),-312,h,2240,1440)
    box(c,'123940' if side<0 else '8c2617',-312,h,2240,1440,.71*lift)
    def point(x,z):
     d=max(87,z+367*lift)
     return 800-(x+102*(1-lift))*994/d,h+(127000+1260000*lift)/d-515*lift
    for i in range(-20,21):
     line(c,'edba65',2.4,[point(71*i,50),point(71*i,3248)],.86)
    for n in range(48,1,-1):
     z=n*72-97-313*lift
     if z+367*lift<95:continue
     y=point(0,z)[1]
     if y<h or y>1148:continue
     line(c,Y,2,[point(-2150,z),point(2150,z)])
     if n%2:continue
     for i in (-6,-4,-2,2,4,6):
      x,y=point(71*i,z);s=842/(z+367*lift)
      if -143<x<1756:
       oval(c,D,x,y,20*s,12*s)
       oval(c,'81382b' if i>0 else '224644',x,y-9*s,20*s,11*s)
       line(c,Y,1.2*s,[(x-16*s,y-6*s),(x-4*s,y-2*s),(x+14*s,y-5*s)])
    if lift>.01:
     for m in (5,11,27):stroke(c,'ffda74',(800+side*m,h),(800+side*m,1066),3,1,lift)
     line(c,'fcd87e',6,[(800,-401),(800,1510)],lift)
   u=S(t,91.59,91.94)
   if side<0:
    duel(c,t,493-702*part-44*lift,749+153*part,2.66-.85*u+.74*part,True,.74-.26*u)
   else:
    duel(c,t,1710-571*u+768*part,1560-821*u+190*part,5.64-3.68*u+1.2*part,False,.33+.33*u)
   letters(c,'楚' if side<0 else '汉',800+side*(516-171*u+883*part),113,149,'f9d991',0,edge=5,op=S(t,91.68,91.81)*(1-S(t,92.04,92.25)))
 to_water(c,t,ford)
