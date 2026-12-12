"""0–3.38. A glint in a slit pupil. Reverse out through layers of a bronze relief."""
from ink import *
from writing import letters,stamp
from refrain import glint
G='fac56b';PALE='ffeb9b';IRON='0c2125';CINNABAR='bf2c13';BRASS='aa7339'
def pupil(c,t):
 b=S(t,.11,.58);v=S(t,.58,1.45)
 lid=.043+.93*b-.13*v+.04*bell(t-.58,.1)
 with at(c,0,0,1,.22):
  for i in range(4):
   p=[(-134,23-i*7),(-114,-42-i*8,-1,-82-i*5,97,-52-i*6),(160,-102-i*8),(116,-47-i*8)]
   line(c,('466f62','dca15a','151d21','e57929')[i],12-2*i,p)
  with at(c,0,0,1,0,lid):
   slit=[(-116,38),(-91,-59,19,-41,108,-44),(81,-4,45,60,-116,38)]
   path(c,slit);c.close_path();c.clip()
   box(c,grad(0,-69,1,77,'ec4822','ffef88','d66c1c'),-126,-98,265,188)
   x=10-26*v
   for i,(r,k) in enumerate([(69,'872815'),(65,'fe751c'),(56,'ffcd45'),(42,'aa3215'),(38,'ffb21b')]):
    oval(c,k,x,0,r)
   for j in range(87):
    with at(c,x,0,1,j*TAU/87-.22*t):
     stroke(c,'932b13' if j%2 else 'fff886',(0,57),(2,14+17*sin(5*j)),2.25)
   poly(c,IRON,[(x-3,-60),(x+12,-37,x+17,13,x+4,61),(x-24,27,x-19,-23,x-3,-60)])
   # The golden river reflected in the eye returns in the last shot.
   line(c,W,2.4,[(x-5,-44),(x-13,-8,x+17,-27,x+3,-10),(x-38,16,x+22,21,x-7,49)],.81)
   oval(c,W,x-23,-14,15,9);oval(c,W,x-8,-20,4.4)
  line(c,PALE,2.7,[(-116,38*lid),(-91*lid,-59*lid,19,-41*lid,108,-44*lid)])
  if t>.12:glint(c,-19,-7,5+87*bell(t-.56,.128),W)
def carving(c,t,layer):
 for side in [-1,1]:
  with at(c,0,0,side,0,1):
   if layer==0:
    for j in range(10):
     a=-.96+.189*j
     with at(c,0,0,1,a+.03*cos(t*3+j)):
      poly(c,['1b4641','112d32','275955'][j%3],[(109,-67),(333,-19,468,-165,541,-98),(460,-66),(693,-178),(594,-27,441,168,119,131)])
      line(c,BRASS,3,[(316,12),(397,-109,534,-48,649,-118)])
    line(c,'70432a',41,[(174,-77),(286,-226),(358,-242),(442,-389)])
    line(c,'efae4d',22,[(174,-77),(286,-226),(358,-242),(442,-389)])
    line(c,'ffd381',14,[(299,-235),(290,-323),(334,-408)])
    line(c,G,14,[(369,-266),(461,-277),(514,-335)])
   if layer==1:
    poly(c,IRON,[(-1,-245),(184,-171),(326,-61),(414,47),(301,80),(347,147),(210,135),(156,233),(60,256),(-2,240)])
    for j in range(6):
     with at(c,0,j*21,1,j*.062):
      poly(c,'26504c',[(33,38),(242,39),(376,8),(262,65),(109,99)])
      line(c,'b48549',3,[(88,65),(237,41),(371,11)])
    with at(c,161,-27,.92):pupil(c,t)
    poly(c,'b64e20',[(15,-65),(122,-158),(278,-137),(380,-199),(349,-116),(148,-93),(88,-49)])
    line(c,G,12,[(19,-64),(139,-146),(308,-141),(386,-211)])
    for k in range(3):stroke(c,G,(81+48*k,-117),(213+84*k,-227-31*k),15)
    poly(c,'408076',[(3,-203),(62,-99),(0,12),(-4,-191)])
    line(c,G,3,[(1,-225),(75,-101),(2,51)])
   if layer==2:
    poly(c,'0c2426',[(-2,-14),(62,28),(146,87),(162,157),(193,207),(143,294),(52,345),(-2,389)])
    poly(c,'30645b',[(-3,112),(81,54),(161,103),(172,144),(77,172),(0,143)])
    oval(c,D,102,106,34,20)
    line(c,G,6,[(0,136),(88,44,172,138,166,76),(149,41),(97,43)])
    line(c,G,5,[(12,29),(34,86),(62,41),(115,7)])
    for j in range(4):
     stroke(c,BRASS,(44+j*38,161),(66+j*41,210-12*j),5.1)
    poly(c,W,[(65,174),(116,167),(78,246),(71,222)])
    line(c,'cc5a25',14,[(0,244),(111,282,191,179,177,141)])
    for j in range(4):
     line(c,G if j==0 else BRASS,6-j,[(70+j*7,123+j*8),(343,238,440,-94,676+20*j,78+43*sin(t*4)),(881,191+j*9,1041,-101,927,-182-33*j)])
    for j in range(7):
     stroke(c,'487565' if j%2 else Y,(7+17*j,251-5*j),(32+j*37,445-14*j),17)
def relief(c,t):
 b=S(t,.73,1.94);drift=1-S(t,.49,1.84);turn=S(t,1.48,2.72)
 # The separate bronze planes sit at different distances from the lens.
 for i,depth in enumerate((.16,0.,-.056)):
  dist=.133+.016*t+.888*b+.13*turn+depth
  z=1/dist
  x=800-161*drift*z
  y=395+48*drift*z-66*turn-55*b
  with at(c,x,y,z,-.12*drift):carving(c,t,i)
def chisel(c,t):
 for side in (-1,1):
  with at(c,800,437,side,0,1):
   for j in range(93):
    age=t-1.936-.07*cos(37*j)
    if age<0:continue
    a=sin(37*j)*1.44;d=age*(797+751*sin(j*63)**2)
    x=170+d*cos(a);y=158+d*sin(a)+381*age**2
    stroke(c,PALE if j%2 else 'dd4116',(x,y),(x-(49+j%22)*cos(a),y-30*sin(a)),2+j%6,0,1-S(age,.22,1.17))
 enter=S(t,1.69,1.94);leave=S(t,2.92,3.19)
 if enter<.02:return
 for i,ch in enumerate('上下五千年'):
  with at(c,800+(i-2)*(252+459*(1-enter)+660*leave),463+(i-2)*-6-(1-enter)*290,1+2.96*(1-enter)+1.37*leave,-.104):
   size=(269,278,331,282,271)[i]
   for x,y,co,e in ((4,13,'180f14',14),(0,5,'91321c',7),(0,0,'ffeb96',1.1)):
    letters(c,ch,x,y,size,co,0,op=enter*(1-leave),edge=e)
   for j in range(5):
    stroke(c,'f9c554',(-110,147+j*5),(108,112+j*5),2.85,0,(.9-j*.16)*enter*(1-leave))
 if 2.16<t<3.19:
  a=S(t,2.16,2.32)
  with at(c,800,686,1+.93*(1-a)):
   box(c,CINNABAR,-142,-43,284,86,a*(1-leave))
   letters(c,'小少焱',0,0,63,W,1,space=1.24,op=a*(1-leave))
def prologue(c,t,draw):
 if t<3.29:
  box(c,grad(0,0,0,900,'0e1c1c','6f2d18','0e1517'),0,0,1600,900)
  for j in range(3):
   clouds(c,t,351*t+j*311,99+334*j,1.22,'d58533',.45,51+j)
  relief(c,t)
  box(c,'10141c',0,0,1600,900,.55*S(t,1.65,1.98))
  for j in range(2):clouds(c,t,-511*t+j*674,891-816*j,1.18,'190f10',.38,31+j)
  flecks(c,t,113,0,11)
  chisel(c,t)
 if t>2.71:
  a=S(t,2.71,3.097);b=S(t,3.03,3.32)
  pts=[(808+(.4+a)*(-25*cos(j*7)+15*sin(11*j)),932-53*j) for j in range(20)]
  if b<1:
   path1=pts[:max(2,round(20*a))]
   line(c,'d76329',19*a+.01,path1,a);line(c,W,6*a+.01,path1,a)
  if b>0:
   with at(c):
    path(c,[(x-1076*b*(.9+.14*sin(i)),y)for i,(x,y)in enumerate(pts)]+[(x+1084*b,y)for x,y in pts[::-1]]);c.close_path();c.clip()
    from origin_dawn import split
    split(c,max(t,3.217))
  if .02<b<.98:
   for k in (-1,1):
    line(c,G,9,[(x+k*1080*b,y)for x,y in pts])
