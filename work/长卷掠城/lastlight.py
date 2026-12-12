"""The underline opens on the last downbeat. The book and the school scarf cross the cut."""
from ink import *
from mountains import sun,pine

def reader(c,t,x,y,s):
 with at(c,x,y,s):
  # Sneaker soles and windblown overshirt, red hair clips echo the girl on the train.
  for side in (-1,1):
   with at(c,side*12,0,side,0,1):
    poly(c,'0a1b26',[(-12,-89),(14,-95),(10,-57),(15,-41),(11,-4),(-3,-4),(-6,-36)])
    stroke(c,'74a49a',(11,-62),(9,-9),3)
    poly(c,'051521',[(-4,-13),(12,-14),(25,-5),(24,0),(-6,0)])
    stroke(c,'ecb05c',(-6,0),(25,-1),2,1)
  poly(c,'061420',[(-16,-152),(-34,-139),(-31,-110),(-47,-53),(-23,-59),(21,-57),(37,-63),(30,-135),(9,-152)])
  poly(c,'134454',[(-13,-144),(9,-144),(22,-131),(24,-94),(18,-63),(-23,-67),(-19,-113)])
  for dr in (-1,1):
   with at(c,dr*24,-134,dr,dr*.11,1):
    poly(c,'0d2a35',[(-7,-7),(5,-6),(13,21),(14,48),(3,49),(-6,26)])
    line(c,'f1a041' if dr>0 else '327884',2.4,[(-5,-8),(7,1),(12,22),(12,43)])
    oval(c,'a6552b',9,54,6,7)
  with at(c,-35,-87,1,-.17):
   box(c,'411e18',-13,-4,26,36);box(c,'fcaf55',-13,-3,6,35)
   box(c,'fedd9e',-9,-3,24,3);box(c,'8c2c1b',-8,1,23,27)
  oval(c,'e18235',4,-169,26,27);oval(c,'0b1825',1,-169,27,28)
  poly(c,'081725',[(18,-187),(32,-180),(30,-173),(35,-167),(30,-168),(26,-151),(19,-157)])
  for i in range(9):
   dy=sin(i*.35+6*t)
   line(c,'0a1725',8-i*.47,[(-16,-175+i),(-53,-186+3*i,-41,-150-17*dy,-77+2*i,-173+21*dy)])
  line(c,'ffc158',2.4,[(-14,-194),(8,-203,30,-190,31,-173)])
  for j in range(2):stroke(c,'e64c1c',(15,-186+j*5),(9,-178+j*6),2.4,1)
  poly(c,'a82516',[(-25,-147),(4,-119),(26,-144),(16,-151),(-8,-147)])
  line(c,'ff6c2b',5,[(-21,-146),(-4,-138),(21,-146)])
  for j in range(2):
   pts=[];lower=[]
   for k in range(43):
    q=k/42
    v=-144-16*q+q*(23*sin(7*q-7*t+2*j)+18*sin(12*q-6*t)+21*j)
    pts.append((-9-q*(177-48*j),v));lower.append((pts[-1][0],v+9+4*cos(6*q)+j))
   poly(c,'c62b19' if j else 'ec371b',pts+lower[::-1]);line(c,'ffae46',1.4,pts)
def hill(c,t,z,i,sign,lift):
 # Bands of stone on opposite banks have different depth and angle.
 f=1/(1+lift*z*.37)
 y=352+(500*z-52)*f;cx=965-132*lift*z
 h=(125+258*z)*f
 tip=cx+sign*f*(80+160*z+167*sin(1.74*i+.3)+55*cos(i*6.85))
 if i==12:tip-=159*f
 if i==10:tip-=358*f
 if i==8:tip-=98*f
 outer=-250 if sign<0 else 1875
 g=random.Random(i*23+sign)
 k=i/15
 shade=blend('bb623d','12414a',S(k,-.14,.5))
 shade=blend(shade,'071621',S(k,.35,.94))
 base=blend('ffd477','a97746',S(k,-.05,.41))
 base=blend(base,'356764',S(k,.19,.67));base=blend(base,'0b2a37',S(k,.56,1))
 pts=[]
 phase=g.random()*6.28;seed=g.random()*23
 for j in range(156):
  p=j/155
  a=sin(8*p+phase)*.24+cos(13*p+seed)*.22+sin(24*p+phase)*.11+cos(p*41+seed)*.052
  a+=sin(78*p+phase)*.04+cos(145*p+seed)*.018+.017*g.random()
  zz=(.56+a+.5*p)*p**.58
  pts.append((L(tip,outer,p),y-h*zz))
 with at(c):
  path(c,pts+[(outer,y+12),(tip+sign*61,y+5)]);c.close_path();c.clip()
  box(c,grad(0,y-h,0,y,shade,(.65,shade),base),-15,-251,1640,1600)
  for j in range(1,len(pts),2):
   x,r=pts[j];k=pts[j-1][1]-r;dx=sign*(16+27*sin(phase+j*.115))
   dy=g.uniform(.22,.85)*max(2,y-r)
   col=Y if k>0 else '10252a'
   poly(c,col,[(x,r-6),(x+sign*23,r),(x+dx,r+dy),(x+dx*.61,r+dy*.64)],.15+.17*g.random())
   stroke(c,col,(x,r),(x+.62*dx,r+dy*.69),1.6,0,.69)
 line(c,'ffd478',.84+.65*z,pts,.86)
 for j in range(6):
  d=2+3*j
  stroke(c,'ffd07b',(tip+sign*(d*3-18),y+d*.29),(outer,y+d*.29),1.5,0,.58)
 if i>=10:
  for j in range(10,145,4):
   x,r=pts[j]
   pine(c,x,r+4,g.uniform(.08,.72)*z,shade)
def valley(c,t):
 dt=t-278.69
 pull=1-exp(-max(0,dt)*1.71)
 lift=1.02*pull+.13*dt
 sx=949-22*lift;sy=206+45*pull
 box(c,grad(0,0,0,421,'491d2e','ce3f21','fc922f','ffdf78'),-20,-21,1650,962)
 for j in range(96):
  a=3+j*.039+.016*t
  poly(c,'ffe58f',[(sx,sy),(sx+1338*cos(a),sy+1338*sin(a)),(sx+1327*cos(a+.023),sy+1327*sin(a+.023))],.045+.05*sin(j*37)**2)
 for j in range(3):clouds(c,t*.81,j*277+22*dt,102+j*78,.84,'fbcd75',.34,63+j)
 sun(c,sx,sy,257-66*pull,False,t*.061)
 for j in range(3):clouds(c,t,j*271+31*dt,268+34*j,.61,'f29641',.53,24+j)
 birds(c,t,841+127*dt,173+20*sin(t*1.87),.56,9,'74301d')
 # Surface and wakes are behind the nearer ridges. Their lit edges form the river.
 box(c,grad(0,288,0,913,'fff4ab','ffcb58','da6125','79291c'),-13,289,1632,676)
 for j in range(475):
  a=(j*.61803)%1
  x=sx+620*sin(41*j)+39*sin(2*t+31*j);y=290+638*a**1.7
  stroke(c,W if j%3 else 'ed8731',(x,y),(x+(46+180*a)*sin(2.51*j+3*t),y),1+a*3,0,.64)
 for j in range(290):
  a=(j*.27183)%1
  x=sx+(64+91*a)*sin(89*j+2*t)*cos(j*.76)
  y=292+623*a
  stroke(c,'fff8bb',(x-6,y),(x+int(15+29*cos(j*5)),y),.8+a*2,0,.25+.44*cos(j+3*t)**2)
 for i in range(16):
  hill(c,t,.016+i**1.81*.0136,i,1 if i%2 else -1,lift)
 birds(c,t,1252-157*dt,128+31*cos(t*.93),1.13,6,'261821',-1)
 near=S(dt,.10,1.22)
 z=1.70-.69*near-.043*dt
 with at(c,411+163*near+11*dt,1253-482*near-12*dt,z):
  cliff=[(-888,-84),(-324,-49),(-247,-23),(-172,-32),(-115,-10),(-43,-16),(23,-5),(84,-11),(158,19),(143,34),(89,39),(63,78),(121,93),(-27,147),(-98,314),(-927,364)]
  poly(c,'071b26',cliff);line(c,'eca246',3.7,cliff[:10])
  for j in range(33):
   x=-8*j-41;yy=-19+9*cos(j*.74)
   stroke(c,'10232b',(x,yy+16),(x-26+19*sin(j+t*4),yy-39*sin(3*j)**2),4)
  for j in range(16):
   x=132-46*j
   poly(c,'285258',[(x,17+4*sin(j)),(x-19,34),(x-89,83+100*sin(j*4)**2),(x-41,62)],.61)
  reader(c,t,0,0,1.08)
 flecks(c,t*.57,68,0,528)
def breakthrough(c,t):
 q=S(t,278.704,279.296)
 if q>=1:valley(c,t);return
 length=S(t,278.55,278.89)
 xs=range(106)
 pts=[(-207+19.2*i,590-113*((i-47)/49)**2+2*cos(i*17)+2*cos(i*6)) for i in xs]
 edges=[]
 for sign in [-1,1]:
  edges.append([(x,y+sign*q*(793+112*sin(i*.056+sign*1.41)+37*cos(i*.114)+10*cos(i*.52)+6*sin(i*11)+6*sin(i*.42))) for i,(x,y) in enumerate(pts)])
 with at(c):
  path(c,edges[0]+edges[1][::-1]);c.close_path();c.clip()
  valley(c,t)
 for side in edges:
  ribbon=side[max(0,35-int(35*length)):min(106,36+int(70*length))]
  if len(ribbon)>1:
   for w,h,b in [(38,'f68823',.28),(16,Y,.77),(5,'fffadb',1)]:
    line(c,h,w,ribbon,b*length)
   for j in range(0,len(ribbon),2):
    x,y=ribbon[j]
    stroke(c,'fff8ae',(x-2,y+18*sin(7*j)),(x+36+57*cos(j),y-7),.65+2*sin(j*35)**2,0,length)
 box(c,'ffc766',0,0,1600,900,.23*bell(t-278.87,.113))
