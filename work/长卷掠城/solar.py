"""One oracle sign opens into the sky. Each painted trail is an animated cubic path."""
from ink import *
from mountains import peaks,sky
from origin_dawn import halo,arc,cinders
from refrain import glint
G='ffcc62';F='fff6bc';C='fc521c'

def record_sun(c,t,record):
 u=S(t,10.16,10.73)
 with at(c,800+128*u,450-105*u,1+1.8*u*u,.11*u):
  c.translate(-800-129*u,-450+81*u)
  record(c,t)
 if t>10.28:
  r=S(t,10.28,10.75)
  halo(c,925,351,912*r+1,Y,r)
  if t>=10.40:
   with at(c):
    c.arc(925,351,1269*S(t,10.4,10.743),0,TAU);c.clip()
    shooting(c,t)
   for k in range(7):
    arc(c,925,351,1269*S(t,10.4,10.743)+k*6,0,TAU,F,3,.7-.087*k)
def frame(t):
 u=lin(t,10.64,12.37);p=S(t,10.55,11.13);q=S(t,11.89,12.39)
 zoom=1+1.39*(1-p)+.069*bell(t-11.86,.21)
 return 935+134*p+66*sin(pi*u),347-40*p+17*q,zoom,-.20+.37*(1-p)+.16*u
def disk(t,i):
 x,y,z,tilt=frame(t)
 a=TAU*i/9-1.07+1.93*S(t,10.52,11.53)+.65*(t-11.1)
 rx=376*z*cos(a);ry=218*z*sin(a)
 return x+rx*cos(tilt)-ry*sin(tilt),y+ry*cos(tilt)+rx*sin(tilt),z*(60+14*sin(a))
def deity(c,t):
 # Graphic silhouette on a ledge, face angled into the light.
 release=S(t,11.453,11.606)
 with at(c,346-27*release,798,1.25-.31*S(t,11.817,12.21),-.05+.076*release):
  for j in range(12):
   with at(c,-22,-356+j*5,1,-.21*sin(5*t+j*.11)):
    line(c,D,17-j*.7,[(0,0),(-111,-25+32*cos(6*t+j*.32),-135,70,-287-35*sin(j*31),25+61*cos(7*t+j*.21))])
    stroke(c,'a34222',(-112,13),(-209,38+41*cos(7*t+j*.21)),2)
  poly(c,D,[(-92,-5),(-40,-131),(27,-192),(92,-140),(156,-1),(105,-2),(39,-86),(-43,-1)])
  poly(c,D,[(-3,-365),(70,-312),(144,-280),(97,-201),(59,-179),(142,-106),(79,-108),(39,-65),(-33,-123),(-137,-84),(-78,-208),(-121,-246),(-46,-318)])
  poly(c,'8e3623',[(-70,-285),(-13,-329),(97,-294),(33,-260),(-12,-198),(-22,-259)])
  poly(c,'d05b2d',[(20,-320),(90,-291),(115,-266),(81,-283),(33,-281)])
  for j in range(5):stroke(c,'dc6728',(-26,-253+14*j),(44,-268+12*j),5)
  with at(c,14,-362,1,-.37+.12*release):
   poly(c,D,[(-68,-43),(-19,-75),(33,-64),(43,-26),(62,-13),(45,-9),(42,22),(7,31),(5,65),(-65,28)])
   poly(c,'a64826',[(-5,-39),(28,-44),(42,-21),(60,-14),(42,-10),(39,19),(18,22),(-7,-1)])
   poly(c,D,[(-6,-28),(36,-21),(41,-30),(18,-15)])
   stroke(c,F,(26,-20),(38,-21),3.9)
   line(c,G,2,[(36,-40),(42,-23),(59,-14),(49,-10)])
   for i in range(3):stroke(c,'fb9c3a',(-33,1+6*i),(-8,14+6*i),3)
   poly(c,'b93318',[(-69,-47),(32,-56),(41,-39),(-65,-26)])
   line(c,Y,3,[(-66,-36),(38,-46)])
   for i in range(3):stroke(c,'17252a',(-29+i*12,-59),(-94+i*23,-121+28*i),21)
  for i in range(5):streamer(c,22,-168+8*i,362+71*cos(i*11),28,1.56*t,R if i%2 else '7d241e',i*.18,66+24*i,G)
  poly(c,R,[(-73,-191),(65,-211),(58,-171),(-86,-122)])
  line(c,Y,4,[(-72,-183),(69,-201)])
  rim=(240+6*release,-355+4*release)
  line(c,D,55,[(68,-289),(134,-310),rim]);stroke(c,'c45c2a',(77,-303),(134,-322),28)
  stroke(c,'84331e',(134,-318),rim,37,.57);stroke(c,G,(137,-331),(233,-369),4)
  left=(-137,-290-21*release);end=(13-101*release,-294+24*release)
  line(c,D,49,[(-55,-282),left,end]);line(c,'9e4127',22,[(-59,-292),left,end])
  # A crescent of living gold. The lower tip sheds light when the sky tears.
  with at(c,*rim,1,-.38+.09*release):
   cres=[(-139,-242),(62,-126,-116,-69,0,0),(-116,69,62,126,-139,242)]
   for w,h in ((18,D),(12,'cb5723'),(5,G),(1,F)):line(c,h,w,cres)
   if t<11.7:
    line(c,F,3.5,[cres[0],(-237+218*release,-14),(-139,242)],1-S(t,11.57,11.73))
   for s in (-1,1):
    stroke(c,G,(-139,242*s),(-192,284*s),8)
   oval(c,D,0,0,22)
  for a,b in [((-42,-292),(-139,-304)),((99,-313),rim)]:
   stroke(c,G,a,b,4,.24)
  for i in range(5):stroke(c,Y,(211-i*7,-361+i*3),(217-i*7,-338+i*3),2.8,1)

def crown(c,t):
 x,y,z,roll=frame(t)
 end=S(t,11.87,12.34)
 halo(c,x,y,z*701,'ff6c14',.74)
 with at(c,x,y,z,roll):
  for k in range(5):
   angle=(k-2)*.11+.18*sin(t*2+k)
   with at(c,0,0,1,angle,.58+.047*k):
    radius=365+k*24+228*end
    arc(c,0,0,radius,0,TAU,G,1.5,.59*(1-end))
    for j in range(12):
     a=j*TAU/12+t*(-1 if k%2 else 1)*.91
     arc(c,0,0,radius+7,a,a+.29+.13*cos(91*j),G if j%3 else F,1.2+3*(k==3),.76*(1-end))
  for i in range(126):
   a=i*TAU/126+.9*t
   r=450+190*end
   v=14+19*(i%7==0)
   stroke(c,G,(r*cos(a),.714*r*sin(a)),((r+v)*cos(a),.714*(r+v)*sin(a)),4 if i%7 else 7,0,.9*(1-end))
  with at(c,0,0,1+.79*end,.18-.29*end):
   for j in range(54):
    a=j*TAU/54+t*.61
    with at(c,0,0,1,a):
     poly(c,G,[(128,0),(154,-9),(191+14*cos(j*3),1),(162,1),(144,12)],.92*(1-end))
   for r in (137,142,149):arc(c,0,0,r,0,TAU,G,2)
   oval(c,grad(0,-155,0,144,'fffac7','ffcc50','ef651d'),0,0,132)
   # The vermilion solar crow lifts its wings and contracts into the sea bird.
   with at(c,0,0,1-.55*end,.1*sin(5*t)+.16*end):
    shade=blend('a62217','241723',end)
    for sign in (-1,1):
     with at(c,0,9,sign,-sign*(.3+.29*sin(7*t)),1):
      for j in range(8):
       with at(c,0,0,1,-.14*j):
        length=121-4*j
        poly(c,shade,[(0,-5),(49,-2,87,9,length,-12),(109,13,64,23,27,15),(0,14)])
        stroke(c,'fd7b28',(12,4),(length-13,2),3)
    poly(c,shade,[(-17,39),(-36,-17,-18,-46,-4,-56),(14,-72,36,-58,34,-44),(62,-35),(28,-34),(21,-30),(32,9,24,32,11,44)])
    oval(c,F,18,-49,4)
    for j in range(-1,2):
     with at(c,0,35,1,-.45*j):
      line(c,shade,7,[(0,0),(-6,18),(0,42),(9,39)])
      stroke(c,shade,(-1,37),(-9,45),6,.3)
   if end>0:oval(c,'fff4a9',0,0,132,a=.31*S(end,.42,.975))
def cubic(p,u):
 a,b,d,e=p
 return vec(vec(vec(a,b,u),vec(b,d,u),u),vec(vec(b,d,u),vec(d,e,u),u),u)
def trim(p,u):
 a,b,d,e=p
 return a,vec(a,b,u),vec(vec(a,b,u),vec(b,d,u),u),cubic(p,u)
def hit(i):return 11.751+(i%3)*.039+(i//3)*.047
def line_of_light(i):
 x,y,r=disk(hit(i),i);j=i-4
 return [(635,357),(734,310),(885+j*31,163+j*62),(x,y)]
def ribbon(c,p,u,opacity,width):
 if opacity<=0 or u<=0:return
 a,b,d,e=trim(p,u)
 pts=[a,(*b,*d,*e)]
 for w,h,v in [(28,'f76a10',.18),(10,Y,.73),(3.8,F,1)]:
  line(c,h,width*w,pts,v*opacity)
 a0=cubic(p,u*.68)
 stroke(c,F,e,a0,11*width,0,opacity)
 if u<1:
  glint(c,*e,min(36,20*width)*opacity)
def solar_flare(c,t):
 start=11.366
 if t<start:return
 for j in range(9):
  h=hit(j);v=lin(t,start+.025*(j%3),h)
  ribbon(c,line_of_light(j),v,1-S(t,h+.04,h+.213),1.4 if j==3 else .95)
 for j in range(63):
  a=j*2.39;v=lin(t,11.73,12.24)
  r=(196+j*12)*v
  p=(1106+r*cos(a),318+r*sin(a))
  stroke(c,F,p,(p[0]+117*v*cos(a),p[1]+117*v*sin(a)),1+j%5,0,.82*(1-S(t,11.91,12.25)))
def shooting(c,t):
 progress=lin(t,10.61,12.37)
 warm=S(t,11.91,12.38)
 sky(c,blend('260e19','143842',warm),blend('9e2119','d08542',warm),'f0982c')
 for i in range(3):clouds(c,t,-339*t+226*i,141+i*189,.75+i*.17,'ed7827',.23,i+33)
 crown(c,t)
 for i in range(9):
  d=t-hit(i);x,y,r=disk(min(t,hit(i)),i)
  if d<0:
   halo(c,x,y,1.9*r,G,.76)
   oval(c,'93291c',x,y,r+4);arc(c,x,y,r+6,0,TAU,G,2.6)
   oval(c,grad(x,y-r,x,y+r,'fffaa9','ffac20','e44319'),x,y,r)
   for j in range(5):
    a=t*(1+j*.17)+j*1.92
    arc(c,x,y,(.76+.04*j)*r,a,a+3,'fff09c',2.5,.85)
   oval(c,F,x,y,r*.31)
  elif d<.579:
   p=lin(d,0,.58)
   halo(c,x,y,228*(1-p),F,.92*bell(d,.096))
   arc(c,x,y,r*(.8+2*p),0,TAU,F,6*(1-p),1-S(d,.01,.272))
   for m in range(20):
    a=m*2.39;dx=cos(a)*p*(187+176*abs(sin(m*9)))
    dy=sin(a)*p*401+710*p*p
    v=(1-p)
    with at(c,x+dx,y+dy,v*(7+14*sin(m)**2),a+13*p):
     poly(c,G if m%2 else C,[(-1,.9),(.12,-.8),(.9,-.35),(.37,1)])
     stroke(c,F,(-1,.88),(.17,-.82),.24)
 peaks(c,799,417*progress,354,('2a1b22','84331e','ffbd53'),19)
 poly(c,D,[(-3,754),(194,715),(382,737),(554,669),(733,705),(596,774),(678,792),(471,916),(-41,956)])
 for j in range(15):
  x=124+j*34
  stroke(c,'a3451b',(x,759-48*sin(.008*x+3)),(x-104,893),8,0,.64)
 enter=S(t,10.52,10.92)
 with at(c,516*(1-enter)-215*S(t,11.956,12.39),417*(1-enter)+153*S(t,11.98,12.39),1):
  deity(c,t)
  halo(c,638,356,181,F,.93*bell(t-11.45,.137))
  if 10.98<t<11.58:
   u=S(t,10.98,11.4)
   line(c,F,5,[(640-287*u,356+78*u),(651,353)],1-S(t,11.47,11.58))
 solar_flare(c,t)
 cinders(c,t,79)
