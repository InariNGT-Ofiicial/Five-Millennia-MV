"""The capital is a cutaway stage. The stair is cut along the same seam as the roof."""
from ink import *
from mountains import *
from pull import foot,joint,leg
def eave(c,w,y,ht):
 # Ridged roof, corner lift and fine tilework
 def roof(v):
  a=abs(v)
  return y-ht*(.095*a*a+.43*a**10)
 poly(c,K,[(-w,roof(1)),(-w*.8,roof(.592)-14,-w*.53,y-.84*ht,-w*.48,y-ht),(w*.48,y-ht),(w*.56,y-.84*ht,w*.78,roof(.57)-14,w,roof(1)),(w*.91,y+11,0,y+38,-w,y-ht*.28)])
 for i in range(-39,40):
  u=i/40;x=w*u
  y2=y-ht*.96
  xx=x*.52
  v=roof(u)
  line(c,'4f6049' if i%4 else 'b2823f',1.45,[(xx,y2),(xx*1.09,y2+ht*.3,x*.89,v-14,x,v)],.86)
 pts=[(w*(j/64),roof(j/64)) for j in range(-64,65)]
 line(c,Y,4.4,pts)
 line(c,'bf5b25',4,[(x,y+8) for x,y in pts])
 line(c,Y,2.6,[(x*.93,y+18) for x,y in pts])
 for i in range(-41,42):
  v=i/42
  oval(c,Y,w*v,roof(v)+5,1.6,2.6)
 for k in (-1,1):
  with at(c,k*w*.5,y-ht,1 if k==1 else -1,0,1):
   poly(c,'452f20',[(-15,4),(9,0),(-4,-29),(17,-18),(22,-24),(21,3),(49,32),(2,16)])
   stroke(c,Y,(22,-24),(19,7),6)
  with at(c,k*w,roof(1),k,0,1):
   stroke(c,Y,(-26,4),(11,-21),4)
   stroke(c,'632b19',(-15,4),(-15,48),1.4,1)
   oval(c,R,-15,31,6,11)
   line(c,Y,1.3,[(-21,26),(-8,26)])
 box(c,Y,-.53*w,y-ht-4,w*1.06,4)
def hall(c,x,y,s,windows=True):
 with at(c,x,y,s):
  box(c,'271d1b',-232,-272,464,273)
  for i in range(-3,3):
   xx=i*77
   box(c,'79311e',xx+5,-181,62,177)
   box(c,'35221c',xx+11,-145,51,145)
   if windows:
    for j in range(5):
     box(c,'e7a444',xx+15+j*9,-132,5,78)
     box(c,'8c4b26',xx+14,-126+14*j,44,2)
   box(c,'ab3820',xx,-181,12,179)
   box(c,Y,xx,-168,1.7,168)
  box(c,R,227,-172,13,172)
  box(c,K,-249,-193,500,48)
  for i in range(-8,9):
   v=i*28
   box(c,'2b5249',v-9,-189,22,37)
   poly(c,'cd7830',[(v-12,-178),(v,-161),(v+12,-178),(v+4,-169),(v+2,-154),(v-2,-154)])
  eave(c,326,-188,95)
  box(c,D,-171,-293,342,58)
  for i in range(-6,7):
   box(c,R,26*i,-280,12,72)
   box(c,Y,26*i,-276,2.5,53)
  eave(c,264,-283,112)
  for p in range(4):
   w=276+p*17
   box(c,K,-w,p*12,w*2,14)
   box(c,Y,-w,p*12,w*2,2)
def tower(c,x,y,s):
 with at(c,x,y,s):
  for j in range(6):
   a=1-.092*j;yy=-j*57
   box(c,D,-61*a,yy-61,122*a,76)
   box(c,R,-47*a,yy-41,93*a,38)
   for k in range(-3,4):box(c,Y,k*12*a,yy-28,3*a,22)
   eave(c,100*a,yy-47,42*a)
  stroke(c,D,(0,-345),(0,-400),8)
  oval(c,Y,0,-368,5)
def exile(c,x,y,t,s):
 with at(c,x,y,s):
  # Lone courtier turns his back on the split.
  poly(c,K,[(-14,-159),(11,-159),(33,-139),(57,-63),(43,-53),(64,-11),(80,1),(-83,0),(-56,-48),(-62,-62),(-37,-139)])
  poly(c,'284748',[(-10,-161),(5,-147),(-26,-110),(-35,-62),(-24,-43),(-5,-78),(-13,-23),(-50,-8),(-25,-96),(-51,-47),(-55,-66),(-34,-134)])
  poly(c,'223234',[(6,-146),(31,-117),(39,-57),(47,-21),(59,-10),(24,-32)])
  oval(c,K,0,-170,17,21);box(c,K,-13,-196,25,18);box(c,D,-32,-195,63,4)
  stroke(c,Y,(-32,-196),(34,-196),2.1)
  stroke(c,Y,(-3,-157),(-33,-136),3)
  stroke(c,Y,(-32,-137),(-63,-63),3.6)
  stroke(c,Y,(-46,-49),(-70,-5),3)
  for i in range(8):stroke(c,'b8894c',(-8,-112),(-47+11*i,-8),.89)
  streamer(c,1,-152,110,10,t,R,.3,25)
  streamer(c,-9,-151,76,5,t,A,4,-5)
def terrace(c):
 for k in (-1,1):
  with at(c,800,518,k,0,1):
   hall(c,671,-78,.72)
   tower(c,878,-124,.9)
   hall(c,486,-38,.63)
   box(c,D,28,5,1275,584)
   for j in range(3):
    y=34+j*63
    box(c,'74321f',127,y,1090,26)
    box(c,Y,130,y-5,1070,3)
    for i in range(20):box(c,'414138',130+i*56,y-29,34,22)
   for j in range(13):
    x=133+65*j
    box(c,'d7984b',x,-49,6,45)
    box(c,R,x,-39,50,23)
    box(c,K,x+7,-33,35,13)
    oval(c,Y,x+3,-51,5)
 hall(c,800,510,1.08)
 poly(c,'51291f',[(650,556),(950,556),(1300,945),(300,945)])
 for j in range(21):
  p=j/21;u=557+394*pow(p,1.46);r=144+350*pow(p,1.46)
  box(c,'181d1a',800-r,u,r*2,9+14*p);box(c,'b77d3e',800-r,u,r*2,2+3*p)
 for k in(-1,1):
  stroke(c,Y,(800+513*k,963),(800+147*k,556),31,.26)
  for j in range(11):
   u=(j/10)**1.6;xx=800+k*(165+400*u);yy=555+408*u
   box(c,D,xx-8,yy-57-41*u,16,70+41*u)
   oval(c,Y,xx,yy-57-41*u,7+7*u)
  line(c,Y,6,[(800+k*162,506),(800+k*569,864)])
@lru_cache(1)
def capital():
 f,c=surface(2304,1152)
 c.identity_matrix();c.translate(352,27)
 terrace(c)
 return f
def flag(c,t,x,y,s,v):
 with at(c,x,y,s):
  stroke(c,D,(0,130),(0,-310),18,.47)
  oval(c,Y,0,-314,8,9)
  streamer(c,0,-302,157,134,t,R,v,64)
  streamer(c,-1,-172,218,19,t,'9e261b',v,45)
  streamer(c,-1,-282,192,13,t,'f5532c',v,-21)
  for i in range(4):stroke(c,'f1ae5c',(-5,-304+34*i),(-5,-289+34*i),4,.4)
def fracture(c,t,big):
 r=random.Random(185)
 pts=[(800+14*cos(j*2)+r.uniform(-23,23),-274+23*j) for j in range(77)]
 progress=S(t,.68,1.01)
 sep=(.14*S(t,1.,1.32)+.86*S(t,1.32,1.99)) if big else S(t,1.,2.56)**.81
 if big and t>.96:
  for j in range(36):
   w=sin(t*2+j*.42)*.21+.22
   a=j*TAU/36
   poly(c,Y,[(800,411),(800+1720*cos(a),411+1053*sin(a)),(800+1720*cos(a+w),411+1053*sin(a+w))],.31*bell(t-1.29,.41))
 for k in (-1,1):
  with at(c,800+k*(9*progress+1310*sep),435+sep*125,1-.24*sep,(.237 if big else .165)*sep*k):
   c.translate(-800,-435)
   path(c,pts+[(800+1530*k,1700),(800+1530*k,-300)]);c.close_path();c.clip()
   c.set_source_surface(capital(),-352,-27);c.paint()
   for i in range(4):
    wind=24*sin(t*4.+i)+114*(1-S(t,0,.67))+(S(t,.98,1.48)*125 if big else 0)
    with at(c,800+k*(296+181*i+wind),541+77*i,-k*(.84+.145*i),-.17*k*bell(t-1.16,.38),.84+.145*i):
     flag(c,t,0,0,1,1.1*i+3*k)
   if progress>0 and sep<.99:
    cut=pts[13:15+int(38*progress)]
    for w,h,a in ((30,'ef4026',.17),(14,A,.8),(5,W,1)):line(c,h,w,cut,a)
 if t>1.:
  for j in range(89):
   r=random.Random(73*j+234)
   a=t-1.-r.random()*.49
   if a<=0:continue
   u=r.uniform(-1,1)
   x=800+u*a*869;y=r.uniform(181,770)-a*r.uniform(80,540)+646*a*a
   with at(c,x,y,r.uniform(2,21),j+t*8):
    poly(c,r.choice((D,K,'c53022',Y)),[(-1,.2),(.4,-.61),(.88,.3),(.49,.9)])
def walker(c,x,y,s,q,j):
 with at(c,x,y,s):
  hip=(0,-92+2.9*cos(2*q*TAU))
  for k in range(2):
   a,b,rot=foot((q+k*.5)%1)
   leg(c,(hip,joint(hip,(a,b),50,50,-1),(a,b),rot),k==0)
  with at(c,0,hip[1]+92):
   col=[K,'142a2a','372726','232221','261f19','213131','193137'][j%7]
   poly(c,col,[(-24,-36),(-18,-145),(16,-158),(27,-111),(15,-92),(25,-52),(-15,-57)])
   stroke(c,Y,(14,-148),(-17,-120),4)
   for b in range(4):
    stroke(c,'60543a',(3,-111),(-18+11*b,-64+4*b),1.3)
   oval(c,K,12,-164,13,18);oval(c,K,5,-180,6)
   stroke(c,GOLD,(21,-157),(8,-122),5)
   if j%5 not in (1,3):
    oval(c,'694830',-14,-125,21,25);stroke(c,Y,(-17,-148),(-4,-119),3)
    poly(c,K,[(-37,-163),(7,-193-6*cos(j)),(52,-166)])
    stroke(c,'967042',(6,-192-6*cos(j)),(-36,-164),3)
   else:streamer(c,16,-149,72,9,q,R,j,8)
   stroke(c,'425848',(17,-151),(-9,-98),12,.29)
   stroke(c,'442f1e',(42,-7),(26,-148),4,.78)
   stroke(c,Y,(14,-127),(29,-105),4)
def refugees(c,t,base,scale,track=0):
 for i in range(29):
  q=.83*t+.254*i
  x=track+scale*(t*.83*116+i*91-665+14*cos(314*i)+13*sin(i*3.5))
  if -100<x<1755:
   with at(c,x,base,scale):
    walker(c,0,0,.89+.085*sin(i*4.6)+.048*cos(i*72),q,i)
def opening(c,n,big=False):
 t=n/30;sep=S(t,1.11,2.53)
 sky(c,'12262b','de6336','ffc976')
 sun(c,800,343-132*sep,307-110*sep,False,.083*t)
 clouds(c,t,-182-264*sep,264,.81,'e9a858',.54)
 horizon(c,t,-188*sep,570,1)
 water(c,t,800,550,904,True)
 for i in range(3):skiff(c,t,350+i*317+t*63,598+i*63,172,i%2)
 birds(c,t,645+152*t,96+21*t,1.2,9)
 if n>=40:
  from atlas import march
  c.push_group()
  shrink=.927+.059*(1-S(n,36,91))
  with at(c,767,365,shrink):
   c.translate(-785,-449);march(c,n)
  c.pop_group_to_source();c.paint_with_alpha(S(n,40,50))
 z=1.12-.15*S(t,0,.89)-sep*.25+.09*bell(t-1.037,.132)
 if big:z=.95+.34*S(t,0,.94)-.33*S(t,1,1.48)-.26*sep+.14*bell(t-1.042,.063)
 with at(c,800,461+31*sep,z):
  c.translate(-800,-462);fracture(c,t,big)
 if big and n<52:
  for k in (-1,1):
   d=S(n,0,29)
   with at(c,800+k*(537+545*d+340*S(n,29,41)),814,2.98*k,.04*k,2.66):
    flag(c,t,0,0,1,4*k)
    streamer(c,0,-217,284,30,t,'88211d',k,-74)
    streamer(c,0,-192,238,13,t,R,k,-74)
 y=858+61*(1-sep)-76*sep
 if n>45:
  d=S(n,45,63);g=cairo.LinearGradient(0,y-227,0,y)
  for p,k in [(0,0),(.4,.1),(.87,.95),(1,.55)]:g.add_color_stop_rgba(p,1,.68,.27,d*k)
  box(c,g,0,y-227,1600,228)
  for j in range(65):
   x=(j*163.3-n*4)%1690-60;yy=y-24-23*cos(67*j)
   stroke(c,W,(x,yy),(x-41,yy),1.63,0,d*.55)
 ridge(c,-t*185,y)
 if t<2.58:
  sc=(1.62+.92*S(t,0,.95)-1.23*S(t,1.,1.71)) if big else 2.39-.74*S(t,0,1.3)-.45*sep
  exile(c,791-1198*S(t,1.44,2.26),y,t,sc)
 if t>1.68:refugees(c,t,y+2,.61+.19*(1-sep),-2044*(1-S(t,1.68,2.81))+76)
 flecks(c,t,191,0)
