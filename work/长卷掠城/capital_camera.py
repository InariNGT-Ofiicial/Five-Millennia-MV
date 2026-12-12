"""Moving camera studies for the capital chapters. The petal wipe follows a ray from the same flower."""
from capital_city import *

# The aperture follows the sung vowel in 开, not the beginning of the line.
KAI=4833/30
def dip(t):
 # Keep the stem and the centre of the bloom on the same axis.
 return 58*(S(t,160.32,160.94)-S(t-KAI,-.024,.124))

def corolla(c,t):
 # Lean into the bud during 我花. At the attack the tip of the outer row
 # springs sideways, followed by three tighter coils, then the push in.
 dt=t-KAI
 hold=S(t,160.32,160.94)
 coil=S(t,160.74,161.065)
 a=S(dt,-.022,.263)
 burst=S(dt,-.024,.124)
 b=S(t,161.50,162.89)
 z=S(dt,.146,1.14)
 r=292+96*hold-66*coil+171*burst+596*a+310*z+1672*b*b
 x=788+25*sin(t*1.83)-297*b-1636*b**3
 y=449+dip(t)-137*sin(pi*b)+101*b+1152*b**2
 theta=.086*sin(2*t)*(1-a)+.18*a+.68*b-.103*hold*(1-burst)
 if dt>0:
  # Reflect the opening out from the bloom across the dark roof tiles.
  spread=S(dt,.003,.247)
  c.set_source(grad(0,0,0,920,'e77b17','a62c11','ce5414'))
  if spread>=1:c.paint()
  else:
   radius=217+1290*spread
   mask=cairo.RadialGradient(x,y,0,x,y,radius)
   for k,v in ((0,1),(.59,1),(.79,.61),(1,0)):
    mask.add_color_stop_rgba(k,1,1,1,v*S(dt,0,.082))
   c.mask(mask)
  for j in range(23):
   q=j*2.4
   d=964-152*(j%4)-752*b
   xx=800+d*sin(q);yy=450+d*.7*cos(q)
   bud(c,xx,yy,(380+141*b)*S(dt,.074+j*.003,.355+j*.003),j)
 halo(c,x,y,569-163*coil*(1-a)+488*a,'e98615',.59-.30*hold+.30*burst)
 # Do not expose the amber backing before the petals themselves fill it.
 with at(c,x,y,r/196,theta):
  if a>.28:
   oval(c,grad(0,-196,0,196,'ac3d16','dd6414','8f2617'),0,0,138*S(a,.28,.81))
 open_tip=1-(1-lin(dt,-.020,.200))**1.29
 opening=.235-.06*hold+.512*open_tip+.323*S(dt,.065,.308)
 bloom(c,x,y,r,opening,t,theta)
 if a<.15:return
 # A closer ring of curled pollen filaments and separate pollen grains.
 with at(c,x,y,r/196,theta):
  for j in range(39):
   q=(j*17)%39
   length=(13+12*q/39)*S(a,.15+.007*q,.9)
   with at(c,0,0,1,j*TAU/39):
    line(c,'f4a71f',1.2,[(0,0),(1,-length*.38,6,-length*.84,3,-length)])
    oval(c,'ffdc58',3,-length,1.4,2.4)
    oval(c,'fff0a4',2.6,-length-.8,.8)
 for i in range(98):
  th=i*2.399963-.4*b
  v=lin(dt,.041+.008*i,.80+.008*i)
  d=r*(.06+.81*v**3)
  if v>0 and v<1:
   x0=x+d*cos(th);y0=y+d*sin(th)
   stroke(c,'fff6ba',(x0,y0),(x0+.18*d*cos(th),y0+.18*d*sin(th)),.8+5*v,.06,.8)
   oval(c,'ffef7b',x0,y0,1.2+7*v)

def chrysanthemum_sea(c,t):
 # A camera retreats above the far bank, then turns to sweep the flowers.
 p=lin(t,162.62,166.14);u=S(p,.07,.78);lift=S(p,.62,1)
 bank=.34-.55*u-.16*lift
 cx=-71+124*u+88*lift
 cz=12+142*p+308*u+84*lift
 h=46+102*u+182*lift
 a,b=sin(.87+.37*lift),cos(.87+.37*lift)
 f=850
 box(c,grad(0,0,0,900,'f5be41','e07a15','8d2c17'),0,0,1600,905)
 with at(c,800,450,1,bank):
  for j in range(44,-5,-1):
   z=j*53-cz; den=b*z+h*a
   if den<32:continue
   yy=f*(h*b-z*a)/den
   if yy>1110 or yy<-1090:continue
   k=f/den
   for i in range(-17,22):
    n=i*181+j*41
    dx=i*61+27*(j%2)+7*sin(n*87)-cx
    if abs(dx)*k>1140+k*68:continue
    dz=z+7*cos(n*7.21)
    dk=f/max(22,b*dz+(h-6*sin(n))*a)
    x=dx*dk;y=dk*((h-6*sin(n))*b-dz*a)
    wave=S(t,162.64+j*.077+.19*sin(i*1.7),163.23+j*.077+.19*sin(i*1.7))
    r=dk*(52+9*cos(n*19.16))*(.05+.96*wave)
    if not (-993-r<x<993+r and -830-r<y<830+r):continue
    if r<5:continue
    with at(c,x,y,1,.1*cos(n+t),.78+.17*lift+.1*cos(n*.14)):
     bud(c,0,0,r,n)
 # Loose petals climb out ahead of the lens.
 for j in range(53):
  v=(j*.61803+p*1.54)%1
  a=2.4*j+.61*p
  x=742+1175*v*cos(a);y=511+761*v*sin(a)
  goldleaf(c,x,y,.06+.98*v**2,j+3*v,7*v+j,j)

def close_petal(c,t,beat,side):
 # One curved petal occludes the entire camera for two frames across a cut.
 v=(t-beat)/.76
 if abs(v)>.58:return
 with at(c,800-6990*v*side,450+1930*v,side,-.28,1):
  poly(c,grad(0,-842,0,944,'b84715','f9971c','ffdf66','e27514'),[(-2034,361),(-1107,-1273,1321,-1396,2241,-343),(1537,1114,-1176,1253,-2034,361)])
  for i in range(22):
   y=65*i-732
   line(c,'ffeb80' if i%3 else 'cd5716',13+5*sin(i),[(-1933,350),(-914,y-201,1052,y-297,2008,-322)],.43)
