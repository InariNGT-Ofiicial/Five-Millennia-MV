"""Village kilns and the earthen ramparts in the last hour of a dynasty."""
from origin_dawn import *

def stars(c,t,h=480):
 for j in range(158):
  x=(j*8369+23*t)%1650-22;y=j*43%h
  a=.6+.36*sin(t*2+j*71)
  oval(c,'eff5d3',x,y,1+j%3,1.1+j%2,a)
  if j%29==0:stroke(c,'ffe6aa',(x,y-9),(x,y+11),2,1,a)
def clay(c,x,y,s,lit=0):
 # Rammed earth in receding courses, with a timber walk along the lip.
 with at(c,x,y,s):
  poly(c,'4c2720',[(-126,51),(-99,-121),(101,-121),(136,39)])
  poly(c,'853e25',[(-126,51),(-99,-121),(21,-119),(47,45)])
  for i in range(8):
   r=108+i*2;y=-117+21*i
   stroke(c,BR,(-r,y),(r,y+1),4,1)
   stroke(c,H,(-r,y+3),(3,y+7),1.5,1)
   for j in range(4):stroke(c,D,(j*47-92,y+11),(j*47-78,y+12),4)
  for i in (-1,1):
   box(c,K,59*i,-203,18,102)
   box(c,'d0823b',59*i,-201,3,95)
  box(c,'321e18',-77,-201,174,55)
  for j in range(7):
   box(c,'ea9a48' if lit else '884522',j*23-64,-187,11,32)
  poly(c,D,[(-158,-202),(-59,-274),(49,-275),(151,-202)])
  line(c,'f2a658',3,[(-155,-201),(-59,-274),(48,-275),(151,-202)])
  for j in range(-14,15):
   stroke(c,'764426' if j%2 else 'a05c2f',(j*4,-272),(j*10,-199),5,1)
  stroke(c,Y,(-167,-201),(159,-201),4,1)
  line(c,INK,8,[(-119,-153),(124,-153)])
  for j in range(-5,6):box(c,INK,j*21-4,-152,8,36)

def settlement(c,t,u,v):
 sky(c,'06142a','1b4d58','ab6c37')
 stars(c,t)
 for i in range(6):
  # Drifting ribbons of smoke backlit by kiln light.
  x=(i*389+126*u-933*v)%2232-312;y=529+57*cos(i)
  halo(c,x,y,233,'ff6319',.59)
  for j in range(5):
   p=[(x-21+j*16,y),(x+8+j*46,y-186,x-256,y-170,x-186+j*16,y-391)]
   line(c,'c5d3bc',11+j*7,p,.049)
  flame(c,x,y,.42,t,i)
  for j in range(22):
   q=(j*.66+1.63*t)%1
   xx=x+56*sin(j+q*3)
   stroke(c,W,(xx,y-148*q),(xx-13,y-158*q),2.3)
 for j in range(15):
  x=(j*143+14-261*v)%2078-182;y=489+33*cos(j*51)
  clay(c,x,y,.55+.17*sin(11*j),j%2)
 box(c,'392721',-38,486,1694,161)
 for i in range(130):
  x=i*13-23
  h=52+23*cos(32*i)
  stroke(c,'70361f' if i%2 else K,(x,540),(x+4,462-h*.34),11,.4)
  stroke(c,H,(x,517),(x+4,469),1.43,1,.45)
 line(c,H,2,[(-19,476),(1643,479)])
 clay(c,1217-328*v,524,1.41,True)
 clay(c,541-328*v,537,1.02,True)

def conflagration(c,t,u,v,w):
 sky(c,'1f1722','b2381e','ff9f37')
 # Jagged fires climb the city, swept smoke contrasting with the static crown.
 for i in range(9):
  x=40+i*205+39*sin(i*34)-97*w
  y=478+103*cos(42*i)
  s=(1.17+.21*cos(i*27))*v
  if s>.003:
   halo(c,x,y,330,'ff7625',.52)
   flame(c,x,y,s,t,i)
  for j in range(4):
   line(c,'361b24',37+j*23,[(x-17*j,y-108),(x+189,y-246,x+24,y-412,x+234+j*73,y-722)],.21+.06*cos(i))
 for i in range(11):
  clay(c,128+183*i-145*u,648+21*cos(i*14),.74+.35*cos(i*87),i%2)
 for d in (-1,1):
  with at(c,800+d*(585+187*u)-97*w,686,d,0,1):
   clay(c,7,29,1.97,True)
   box(c,'5e2820',-382,-24,948,339)
   for j in range(15):
    stroke(c,BR,(-370,j*17),(577,j*17),9,1)
   for i in range(9):
    box(c,'2f1920',-353+78*i,-109,31,168)
    box(c,'d4863a',-344+78*i,-108,4,152)
    box(c,'2e171b',-383,-95,827,16)
   if v>.003:flame(c,0,-165,1.37*v,t,d)
  with at(c,800+d*(779-116*w),432,1,0,1):
   stroke(c,INK,(0,-371),(0,488),33,1)
   streamer(c,0,-302,277,203,t,MAR,d,182)
   streamer(c,0,-154,307,17,t,Y,d,199)
