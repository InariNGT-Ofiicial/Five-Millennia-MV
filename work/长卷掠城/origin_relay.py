from origin_dawn import *
def rain(c,t):
 for j in range(93):
  x=(j*314+1301*t)%1761-103
  y=(j*827+2097*t)%1400-311
  stroke(c,W,(x,y),(x+124,y+198),2,1,.42)
def thunder(c,t):
 u=S(t,18.54,19.4);v=S(t,19.35,20.34)
 from origin_twilight import vortex
 vortex(c,t,u)
 # Stone veins and veins of lightning trace the same serrated fault.
 with at(c,815+111*u,782+87*u,.86+.33*u,.037*sin(t*51)*bell(t-19.4,.22)):
  for k in (-1,1):
   with at(c,0,-260,k,-v*k*.95,1):
    p=[(0,-20),(91,-55),(53,-79),(126,-140),(93,-169),(51,-158),(121,-268),(84,-241),(145,-321),(82,-345),(125,-442),(90,-576),(72,-783),(241,-863),(243,-517),(274,-485),(247,-353),(314,-307),(254,-189),(219,-49),(235,188),(0,234)]
    poly(c,K,p);line(c,H,2.7,p)
    for j in range(21):
     x=116+6*j;y=-493+109*sin(51*j)
     stroke(c,'4b6a62' if j%3 else '8da593',(x,y),(x+15*sin(7*j),191),j%8+2,0,.67)
    f=int(1+13*S(t,18.82,19.46))
    if f>1:
     for w,h,a in [(58,A,.32),(22,Y,.72),(11,W,1.)]:line(c,h,w,p[:f],a)
    poly(c,'1b353c',[(0,148),(201,-55),(239,139),(275,244),(153,322),(0,263)])
    for j in range(13):stroke(c,'527879',(j*14+30,173),(j*11+51,115*sin(j)),8)
  if t>19.24:
   for i in range(70):
    a=i*34;r=(252+688*abs(cos(i)))*v
    x=r*cos(a);y=-441+r*sin(a)+414*v*v
    with at(c,x,y,1+i%31,a+3*v):
     poly(c,D,[(-1,-1),(.4,-.41),(1.36,.45),(0,1.12),(-1,.12)])
     stroke(c,Y,(-1,-1),(.4,-.4),.16)
  glint(c,0,-341,3+452*bell(t-19.4,.118))
 if t<19.76:
  with at(c,217-70*u,434,2.97+.31*u,-.21):
   poly(c,'0c353a',[(-59,11),(30,26),(16,114),(111,129),(224,286),(-211,306),(-167,75)])
   for k in range(7):line(c,'55999a',5,[(-81,128+k*16),(69,83+k*12),(133,197+k*16)])
   with at(c,0,0,1,-.14-.51*u):
    for j in range(11):
     streamer(c,-33,-123+14*j,185+117*sin(31*j),38,t*1.6,'113033',j*.39,173-21*j,'579787')
    poly(c,'24474a',[(-77,-113),(65,-139),(109,-73),(94,-35),(141,14),(109,27),(116,71),(41,98),(-57,35)])
    poly(c,'659785',[(-22,-123),(72,-114),(98,-71),(26,-68),(71,-34),(-6,-7),(-47,-32)])
    poly(c,'689d92',[(68,-33),(93,-31),(137,13),(108,7),(78,3)])
    poly(c,K,[(-24,-79),(82,-52),(124,-81),(85,-14),(41,-16)])
    poly(c,H,[(12,-58),(79,-46),(100,-55),(72,-26),(45,-29)])
    oval(c,'ba3d17',73,-39,10,13);oval(c,K,78,-41,3,8)
    line(c,Y,4,[(-32,-104),(49,-69),(101,-76)])
    line(c,'173136',14,[(-13,1),(48,46),(113,36)])
    for i in range(8):stroke(c,W,(31+10*i,42),(34+10*i,53),5,.25)
    for j in range(3):
     line(c,H,2.4,[(-89,-46),(-29+j*10,-6),(5+j*14,41),(65+j*8,71)])
    for j in range(8):
     line(c,Y,2.4,[(-21,-119),(17,-147),(11-j*5,-211),(-28-j*4,-238)])
    arc(c,-57,-4,31,0,TAU,H,6)
 if 18.96<t<20.29:
  # The fault throws long branching fractures through the sky itself.
  for arm in range(7):
   g=random.Random(481+arm)
   a=arm*.77+1.07
   p=S(t,19.21+.038*(arm%3),19.55+.016*arm)
   if p<.001:continue
   road=[(894,370)]
   for j in range(28):
    r=(54+41*j)*p;off=g.uniform(-135,135)*min(1,r/284)
    road.append((894+r*cos(a)-off*sin(a),370-.76*r*sin(a)+off*cos(a)))
   power=(1-S(t,19.56+arm*.04,19.89+.045*arm))*p
   for w,h,op in [(26,'67e8ef',.21),(9,'9ff6eb',.67),(3,'ffecad',.99)]:
    line(c,h,w,road,power*op)
   for k in (7,13,18):
    x,y=road[k]
    line(c,'b2eeed',2,[(x,y),(x+91*sin(k+a),y+34*cos(a)),(x+113*sin(k+a),y-65),(x+180*sin(k+a),y-124)],.91*power)
 surge(c,t,489+110*v,933,1.37,t,'245b5b')
 surge(c,t,1367-187*v,856,1.4,t+.7,'143744')
 rain(c,t)
 box(c,W,0,0,1600,900,.48*bell(t-19.45,.075))

def trunk(c,t):
 # Project a world tree rotating away from the eye. Its upper face becomes a road.
 u=S(t,20.38,21.55);v=S(t,21.42,23.66);a=pi*.5*u
 travel=650*(.38*v+.62*S(t,21.88,23.34))
 dx=234-150*S(t,20.53,21.93)-84*v-128*sin(pi*v)
 cam=365+18*sin(pi*u)-69*S(t,21.95,23.39)
 def proj(x,h,z,d=0):
  y=h*cos(a)+(d-z)*sin(a)
  depth=788+h*sin(a)+z*cos(a)-travel
  if depth<=88:depth=88
  return 800+(x+dx)*1135/depth,252+1135*(cam-y)/depth
 from origin_twilight import night
 night(c,t,u,v)
 # Trunk edge projections share the position of every branch root.
 top=3050
 for i in range(25):
  s=-1 if i%2 else 1;h=2911-i*99
  if h<travel-548: continue
  branch=[proj(s*99,h,0),proj(s*291,h+84,0),proj(s*515,h+304,0),proj(s*587,h+487,0)]
  thick=26+10*sin(i*6)
  for j in range(3):
   stroke(c,K,branch[j],branch[j+1],thick*(1-j/3),.62)
   stroke(c,Y,branch[j],branch[j+1],3)
   if j:
    x,y=branch[j]
    if -109<x<1740:
     for k in range(4):oval(c,'184037' if k%2 else '7e7236',x+31*sin(k*17+i),y-15-41*abs(cos(k*41+i)),59+30*sin(k),28+17*sin(i))
 minH=max(0,travel-565)
 def aedge(x,h):return proj(x,h,-103+17*(x/165)**2)
 poly(c,'3f251d',[proj(-133,minH,98),aedge(-139,minH),aedge(139,minH),proj(133,minH,98),proj(128,top,81),proj(-128,top,81)])
 poly(c,'743d22',[proj(-133,minH,98),aedge(-139,minH),aedge(139,minH),proj(133,minH,98)])
 for j in range(-8,9):stroke(c,Y,aedge(15*j,minH),proj(14*j,minH,98),2)
 poly(c,grad(0,85,0,913,'e7ba66','af6032','421e1e'),[aedge(-139,minH),aedge(-128,top),aedge(128,top),aedge(139,minH)])
 for j in range(44):
  x=-132+j*6
  p=[aedge(x+4*sin(k*.63+j),L(minH,top,k/38)) for k in range(39)]
  line(c,'552c1d' if j%3 else 'e7b368',2.8+(j%7)*.7,p,.77)
 for k in (-1,1):
  line(c,H,11,[aedge(137*k,minH),aedge(129*k,top)])
 # The bank meets the trunk at its hinge. One back view, a single path from bank to wood.
 def ground(x,z,lift=0):
  scale=1135/max(70,788+z-travel)
  return 800+(x+dx)*scale,252+scale*(cam-103-lift),scale
 rim=ground(0,-103*cos(a))[1]
 if rim<915:ridge(c,dx*1.34,rim)
 from origin_backs import pilgrim
 pilgrim(c,t,ground)
 leaves=S(t,21.73,22.87)
 flecks(c,t,107,1)
 if leaves:
  for i in range(27):
   x=(1753-(t*287+i*344)%2270)+151*sin(i*31+t*3)
   y=(t*224+i*687)%1170-130
   with at(c,x,y,leaves*(.48+.45*sin(i*13)),t+i):
    poly(c,BR if i%2 else Y,[(-48,0),(-37,-36,17,-27,45,2),(9,34,-36,33,-48,0)])
    stroke(c,K,(-70,0),(35,0),3)

def bronze(c,s=1):
 # Tripod bronze, double handles, confronting animal masks in repoussé.
 with at(c,0,0,s):
  for j in (0,-1,1):
   with at(c,j*125,44,1,-.088*j):
    poly(c,K,[(-28,-8),(28,-6),(18,144),(0,148),(-17,145)])
    box(c,JADE,-19,-7,18,148)
    for i in range(5):
     line(c,Y,2,[(-21,13*i),(-8,6+13*i),(18,13*i)])
    stroke(c,Y,(-16,126),(20,126),4,1)
  for d in (-1,1):
   with at(c,152*d,-176,d,0,1):
    line(c,D,34,[(30,0),(39,-62),(38,-151,-54,-127,-45,-65),(-46,0)])
    line(c,Y,5,[(30,0),(39,-62),(38,-151,-54,-127,-45,-65),(-46,0)])
  body=[(-237,-178),(-222,-8,-186,89,0,92),(194,87,218,-37,237,-178)]
  poly(c,grad(-227,0,220,0,'90683b','517269','164440','102a2b','715231'),body);line(c,Y,4,body)
  box(c,D,-246,-199,492,41)
  box(c,H,-246,-198,492,5)
  box(c,Y,-234,-161,468,4)
  for i in range(7):ornament(c,(i-3)*68,-178,.33,1,1)
  for d in (-1,1):
   with at(c,0,0,d,0,1):
    for i in range(4):arc(c,0,-98,130+11*i,.68,1.48,Y,3.2)
    line(c,K,18,[(11,-119),(83,-68),(191,-126),(161,-40),(117,-23),(69,-27),(37,-43)])
    line(c,Y,3,[(11,-119),(83,-68),(191,-126),(161,-40),(117,-23),(69,-27),(37,-43)])
    for i in range(3):arc(c,91,-53,29-8*i,0,TAU,H,3)
    oval(c,K,91,-53,9)
    line(c,Y,5,[(0,-8),(51,-3),(19,31),(73,19),(53,48)])
    for i in range(6):
     x=122-12*i
     stroke(c,Y,(x,-134),(x-16,-102-i*4),3,1)
  box(c,INK,-14,-214,28,293);box(c,Y,-16,-210,4,288)
  for j in range(23):box(c,JADE,-11,-200+12*j,26,7)
def curtain(c,t):
 u=S(t,23.42,24.36);p=S(t,24.83,26.89);z=S(t,26.5,28.23)
 from origin_twilight import shrine
 shrine(c,t,p,z)
 ridge(c,t*71,726)
 for j in range(15):
  x=800+(j-7)*78*(1+p)
  if -40<x<1640:shoulder(c,x,737,.71+.26*cos(15*j),t,ribbon=False,robe=('834226','4d4a2b','2c4643')[j%3])
 with at(c,800,536-67*p,1+.59*p+2.01*z):
  bronze(c)
 for d in (-1,1):
  with at(c,800+(((1-u)*917)+957*p)*d,0,d,0,1):
   for i in range(10):
    x=i*89
    with at(c,x,386,1,.035*(1-u)+.044*p):
     box(c,'361f18',0,-621,90,1304)
     box(c,grad(2,0,88,0,'582716' if i%3 else BR,'a55529','63311f'),4,-621,81,1304)
     for j in range(4):
      stroke(c,H,(12+j*15,-574),(7+j*17,751),1.5,1,.45)
      with at(c,44,37+174*(j-1),.41):
       glyph(c,(i+j+1)%3 if (i+j)%6==3 else i+j,1,Y)
     for j in (-1,1):
      box(c,'321f18',0,254*j,95,29)
      for k in range(4):stroke(c,Y,(13*k,254*j+26),(33+13*k,254*j),2,.67)
   box(c,INK,-8,-40,15,1063)
   stroke(c,Y,(4,-36),(3,977),6,1)
 if u>.05 and p<1:
  for d in (-1,1):
   y=S(t,23.73,24.61)*(1-S(t,24.92,25.68))
   x=800+d*(174+1151*p)
   box(c,'531e17',x-79,142,158,431,.94*y)
   line(c,Y,3,[(x-71,150),(x+71,150),(x+71,566),(x-71,566),(x-71,150)],y)
   letters(c,'神话' if d==1 else '史册',x,365,133,'ffeea1',0,edge=5,vertical=True,op=y,space=1.21)
 cinders(c,t,95)
 if t>27.05:
  flame(c,800,971,3.9*S(t,27.04,28.1),t)
  halo(c,800,623,702,'ff8127',S(t,27.16,28.08))

def relay(c,t):
 if t<20.36:thunder(c,t)
 elif t<23.51:trunk(c,t)
 elif t<28.11:curtain(c,t)
 else:
  from origin_dynasty import ascension
  ascension(c,t)
