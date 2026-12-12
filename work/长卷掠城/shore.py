from ink import *
from pull import procession
from mountains import *
def haul(c,n,big=False):
 t=(n-279)/30;now=t+9.3
 lift=S(t,1.31,2.48) if big else S(t,1.24,2.99)
 kick=bell(t-1.57,.136);lock=S(t,2.05,2.51) if big else S(t,2.52,2.97)
 pressure=.46+.25*cos(2*TAU*t/.98)+.21*kick-.15*lock
 # Track the lead man. Hold the horizon below him as he comes up to camera.
 s=1.94+.27*S(t,0,1.38)+6.82*lift+.36*kick+.26*lock
 root=1068+126*S(t,0,1.55)-923*lift
 ground=725+27*t+2.6*s*sin(2*TAU*t/.98)
 ground=L(ground,557+(138-7*pressure-3.35*cos((t/.98+.135)*TAU*2-.27))*s,lift)+400*lift*(1-lift)
 # On the downbeat the line leaves the paper under load. Track its contact with the first hand.
 grip=1-S(n,280,300) if big else 0
 if grip>0:
  ground=L(ground,497+(139-9*pressure-3.35*cos((t/.98+.135)*TAU*2-.27))*8.7,grip)
  root=L(root,993-97*8.7,grip)
  s=L(s,8.7,grip)
 screen=root-s*116*t/.98
 q=.17*S(t,1.24,2.99)
 sky(c,'392823','db6535','efc67c')
 x=1015-54*t-132*lift
 sun(c,x,354+145*lift,252+366*lift+338*grip,False,now*.08)
 clouds(c,now,-t*63,255,1,'fdbb62',.55)
 horizon(c,now,t*126,568+223*lift+345*grip,1)
 birds(c,now,576+124*t,164-38*t,1,8)
 base=539+218*lift+346*grip
 water(c,now,x,base,945+282*lift,True)
 for i in range(4):skiff(c,now,200+i*380-90*t,base+16+26*(i%3),139+i*20,True)
 royal(c,now,350+58*t-600*lift,base+57,470+180*lift)
 # The first plane walks further into the distance. It never overtakes the leading figure.
 if lift<.8:
  far=base+120+182*lift+179*grip
  ridge(c,1688-64*t-(t+.24)/.98*116*1.13,far,sc=.51)
  procession(c,t+.24,1688-64*t,far,1.13,pressure,False)
  box(c,'d77a43',0,far,1600,19,.29)
 if ground<980:
  ridge(c,screen,ground,sc=s/1.95)
  box(c,grad(0,ground,0,920,'142325','08131c'),0,ground+6,1600,max(0,980-ground))
  for j in range(121):
   a=(j*7.5-116*t/.98+root/s+70)%(1910/s)-70
   stroke(c,Y,(a*s,ground+14+27*cos(2*j)),(a*s+37*sin(j),ground+13+27*cos(2*j)),1.4,.08,.27)
 procession(c,t,root,ground,s,pressure)
 if ground<1090:rushes(c,now,screen*1.3,ground+145,1.33)
 # Loose chips of ochre let go as the train tightens the line.
 flecks(c,now,142,0,18)
 if lock>.02:
  for j in range(7):
   u=t-((2.23 if big else 2.49)+j*.105)
   if 0<u<.47:
    xx=root+(81+1.6*j)*s-110*u;yy=ground+s*(-162+j*1.02)+1580*u*u
    stroke(c,W,(xx,yy),(xx+5,yy-32*u),3,0,.63)
if __name__=='__main__':
 for n in (281,301,325,340,355,372):
  f,c=surface(864,486);haul(c,n);f.write_to_png(str(TMP/f"shore{n}.png"))
