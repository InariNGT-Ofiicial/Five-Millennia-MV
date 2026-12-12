"""Small gold line drawings cut for the film, in a 92-unit roundel."""
from math import cos,sin,pi,hypot
import cairo
from ink import at,path
def badge(tag):
 art=[]
 c=cairo.Context(cairo.RecordingSurface(cairo.CONTENT_ALPHA,None));c.set_tolerance(.49)
 def add():
  art.append([c.user_to_device(*p) for k,p in c.copy_path_flat() if len(p)==2]);c.new_path()
 def blob(*pt):
  path(c,pt);add()
 def stroke(*pt,w=3.4,t=1):
  path(c,pt);v=[p for k,p in c.copy_path_flat() if len(p)==2];c.new_path()
  hi=[];lo=[]
  for j,(x,y) in enumerate(v):
   u,l=v[min(len(v)-1,j+1)];a,b=v[max(j-1,0)];u-=a;l-=b
   h=w*.5*(1+(t-1)*j/(len(v)-1))/(hypot(u,l)or 1)
   hi.append((x-l*h,y+u*h));lo.append((x+l*h,y-u*h))
  blob(*(hi+lo[::-1]))
 def fan(x,y,r,a=0,b=2*pi,w=3.4,s=1):
  stroke(*[(x+r*cos(a+(b-a)*k/26),y+r*s*sin(a+(b-a)*k/26)) for k in range(27)],w=w)
 def dot(x,y,r):
  c.new_path();c.arc(x,y,r,0,pi*2);add()
 def petal(x,y,a,r,h):
  with at(c,x,y,1,a):
   blob((0,0),(-h,-.6*r,-.15*h,-.85*r,0,-r),(h,-.8*r,h,-.38*r,0,0))
 def ripple(x,y,w=1):
  with at(c,x,y,w):stroke((-36,4),(-26,5,-22,-6,-11,-2),(6,5,14,6,36,-3),t=.25)
 def mountain():
  stroke((-39,17),(-14,-19),(-3,-8),(8,-28),(36,9),w=4)
  blob((8,-27),(-8,15),(9,1),(21,8))
 if tag=='sky':
  for d in (0,pi):
   with at(c,0,0,1,d):
    stroke((-36,-9),(0,-39),(36,-12),w=4.8)
    blob((0,-31),(-19,-9),(0,-18),(24,-5))
  dot(0,0,12)
 elif tag=='clay':
  dot(0,-23,10);stroke((-24,-24),(-19,0,18,0,24,-24),w=5,t=.6)
  blob((-7,-8),(9,-6),(6,0),(20,26),(0,16),(-19,27),(-8,0))
  stroke((-31,12),(-16,37,0,42,30,15),w=4,t=.1)
 elif tag in ('river','earth','desert','pass','storm'):
  if tag=='desert':
   dot(8,-16,14)
   for i in range(3):stroke((-34,16-i*8),(-2,-7-i*5,12,26-i*10,37,1-i*6),w=4.5,t=.32)
  elif tag=='storm':
   blob((5,-39),(-25,5),(-5,6),(-14,40),(27,-11),(6,-10),(15,-35))
   stroke((25,9),(31,14),(33,24));stroke((-35,-9),(-30,-15),(-27,-22))
  else:
   mountain()
   if tag=='pass':
    stroke((-32,12),(-15,8),(-14,3),(10,3),(10,8),(31,13),w=5)
    stroke((-19,16),(0,10),(18,16));blob((-8,24),(0,12),(7,24))
   elif tag=='earth':
    dot(-20,-24,6)
    for i in range(3):stroke((-31+i*6,15+i*8),(20-i*4,14+i*8),w=4-i)
   else:ripple(0,15);ripple(-2,25,.75);ripple(2,33,.52)
 elif tag=='bone':
  stroke((-28,18),(-24,-22),(0,-38),(25,-18),(26,15),(0,35),(-28,18))
  stroke((0,-30),(0,26),w=4)
  for k in (-1,1):stroke((0,4*k),(16*k,17*k),w=4)
  dot(-10,13,3);dot(12,-14,3)
 elif tag in ('sun','star','snow','knot'):
  n={'sun':10,'star':5,'snow':6,'knot':4}[tag]
  for k in range(n):
   with at(c,0,0,1,k*2*pi/n):
    if tag=='sun':
     dot(0,-31,5);stroke((0,-21),(0,-13),t=.3)
    elif tag=='star':
     blob((0,-41),(-6,-7),(0,0),(8,-11))
     dot(20,-28,3.4)
    elif tag=='snow':
     stroke((0,-40),(0,0));stroke((-10,-30),(0,-19),(10,-30))
    else:
     stroke((0,-10),(13,-24),(0,-38),(-13,-24),(0,-10),w=4)
     stroke((-9,-8),(8,-8))
  if tag=='sun':dot(0,0,12)
 elif tag in ('feather','quill'):
  with at(c,0,0,1,.65):
   stroke((0,41),(6,1,-9,-19,0,-38),w=4,t=.43)
   if tag=='feather':
    for k in range(6):
     for d in (-1,1):stroke((0,23-k*8),(d*19,-4-k*6),w=5.7,t=.21)
   else:
    blob((0,-41),(-9,-26,-20,-20,-6,-3),(11,-4,12,-19,0,-41))
    stroke((5,32),(5,-2))
  if tag=='quill':ripple(12,24,.56)
 elif tag in ('ding','bowl','cup','seal','crown'):
  if tag=='seal':
   stroke((-26,-4),(-26,24),(25,24),(25,-4),(-26,-4),w=6)
   blob((-19,-11),(-11,-30),(10,-30),(20,-11));stroke((-13,9),(13,9))
  elif tag=='crown':
   blob((-39,-19),(0,-28),(37,-19),(27,-8),(-27,-8))
   for k in range(7):
    h=21-abs(k-3)*4
    stroke((-25+k*8,-7),(-25+k*8,h),w=2);dot(-25+k*8,h+4,3.2)
  else:
   fan(0,-9,30,0,pi,w=4.5,s=.83);fan(0,-10,31,w=3,s=.21)
   stroke((-13,24),(13,24),w=5)
   if tag=='ding':
    for d in (-1,1):
     stroke((d*14,-16),(d*15,-29),(d*25,-26),(d*25,-12))
     stroke((d*14,12),(d*21,28),w=6,t=.53)
    stroke((-16,0),(0,8),(16,0))
   if tag=='cup':stroke((-29,-9),(-50,-16,-28,13,-17,10));stroke((0,13),(0,24),w=6)
   if tag=='bowl':stroke((6,-1),(-2,4),(3,8),(-3,13),w=2.1)
 elif tag in ('fire','flame','torch'):
  with at(c,0,-12 if tag=='torch' else 1,.72 if tag=='torch' else .97):
   blob((-1,-39),(5,-14,-29,-5,-27,14),(-34,2),(-31,26,-24,31,-3,37),(-16,22,-9,12,4,5),(5,20,18,20,9,36),(32,21,25,11,31,-8),(19,3),(19,-15,8,-32,-1,-39))
  if tag=='torch':blob((-10,14),(14,14),(3,40),(-3,40))
  if tag=='flame':stroke((-24,27),(0,16),(24,27),w=5)
 elif tag in ('flower','mum','lotus'):
  if tag=='lotus':
   for a in range(-2,3):petal(0,14,a*.59,46-3*abs(a),11)
   ripple(0,21,.79)
  else:
   count=15 if tag=='mum' else 5
   dot(0,0,6)
   for k in range(count):
    a=k*2*pi/count
    with at(c,0,0,1,a):
     if count==5:
      petal(0,-9,0,27,15);dot(17,-22,3)
     else:petal(0,-7,.1,26+6*cos(k*3),6.7)
 elif tag in ('branch','orchid','leaf'):
  if tag=='branch':
   stroke((-6,34),(-14,13,11,13,5,-7),(0,-21,11,-26,25,-25),w=7,t=.2)
   stroke((6,4),(16,-6),(27,-4),(37,-12),w=3.5,t=.5)
   stroke((6,-9),(-14,-8),(-24,-21),(-28,-17),t=.2)
   dot(-11,-25,4);dot(20,6,3)
  elif tag=='orchid':
   stroke((-18,22),(-13,-18,18,-28,31,-17),t=.5)
   for i in range(5):petal(-18,22,-.39+i*.52,43+11*cos(3.4*i),5)
   for k in range(4):petal(13,-15,k*pi/2+.6,17,6)
  else:
   stroke((-21,33),(-2,-29),t=.51)
   for x,y,d in [(-11,10,1),(-4,-9,-1),(1,-22,1)]:
    stroke((x,y),(x+19*d,y-2));petal(x+13*d,y-2,2.53*d,24,7);petal(x,y,d,25,7)
 elif tag in ('tower','gate','tent'):
  if tag=='tent':
   stroke((-36,2),(-4,-24),(6,-24),(35,2),(-36,2),w=4)
   stroke((-27,4),(-24,20),(23,20),(27,2),w=5)
   for i in range(3):stroke((-9+i*9,3),(-9+i*9,20))
  else:
   for k in ([0,1] if tag=='tower' else [0]):
    with at(c,0,-13*k,1-.27*k):
     blob((-37,-11),(-14,-5,-10,-17,-2,-22),(0,-32),(3,-22),(10,-14,14,-6,37,-11),(25,-1),(-27,-1))
     for d in (-22,-12,12,22):stroke((d,0),(d,21),w=4)
   stroke((-27,21),(27,21),w=5)
   if tag=='gate':fan(0,15,7,pi,pi*2)
 elif tag in ('boat','sail','wave'):
  if tag=='wave':
   for i in range(3):
    stroke((-32,9*i),(-10,-2+7*i,10,-36+12*i,31,-12+9*i),w=5,t=.29)
   dot(-18,-14,8)
  else:
   blob((-39,9),(-14,13),(30,8),(19,21),(-19,21))
   if tag=='sail':
    stroke((-2,-35),(-2,10));blob((2,-27),(22,-7),(25,4),(2,4));blob((-8,-23),(-8,2),(-26,3))
   else:blob((-29,-7),(-11,-24),(5,-24),(25,0),(-29,0));stroke((-16,0),(-16,11));stroke((18,0),(17,11))
   ripple(-5,28,.6)
 elif tag in ('geese','raven'):
  for x,y,z in ([(0,7,1),(4,-18,.56)] if tag=='geese' else [(0,0,1)]):
   with at(c,x,y,z):
    blob((-39,-13),(-6,-8),(0,1),(14,-11),(38,-18),(10,3),(0,16),(-10,1))
    if tag=='raven':
     stroke((0,0),(1,-12),(11,-16),w=6);fan(0,0,29,.26,2.83)
     for k in range(3):stroke((0,11),(-14+k*11,25),w=4,t=.1)
 elif tag=='cloud':
  stroke((-36,8),(-34,-13,-25,-14,-12,-10),(-14,-37,23,-35,24,-15),(40,-11,36,9,20,9),(-24,10),w=4)
  fan(3,-8,10,-pi*.31,1.45*pi)
  stroke((-21,19),(31,19),w=4,t=.45);stroke((-11,26),(11,26),t=.27)
 elif tag=='fish':
  blob((-22,0),(-5,-19,19,-24,36,-3),(20,16,-3,17,-22,0))
  blob((-14,0),(-33,-15),(-29,2),(-32,18))
  ripple(0,23,.68);stroke((-7,-11),(3,-23),(13,-17))
 elif tag in ('book','scroll'):
  if tag=='book':
   for d in (-1,1):stroke((0,-16),(d*15,-24),(d*31,-19),(d*31,15),(d*13,12),(0,22),(0,-16),w=4)
  else:
   for k in range(-2,3):stroke((k*11,-30+abs(k)*2),(k*11,30-abs(k)*2),w=6)
   for y in (-14,16):stroke((-31,y),(31,y),w=3)
 elif tag in ('jade','coin','disc'):
  fan(0,0,31,w=5)
  if tag=='coin':stroke((-12,-12),(12,-12),(12,12),(-12,12),(-12,-12),w=5)
  elif tag=='jade':
   fan(0,0,17,.7,5.53,w=6);blob((0,5),(11,14),(0,39),(-10,14))
  else:
   fan(0,0,11,w=3)
   for i in range(12):dot(21*cos(i*pi/6),21*sin(i*pi/6),2.6)
 elif tag in ('moon','game'):
  if tag=='game':
   for k in (-21,0,21):
    stroke((-29,k),(29,k),w=2);stroke((k,-29),(k,29),w=2)
   dot(-18,0,9);dot(16,-17,9);fan(11,15,9)
  else:
   blob((12,-36),(-41,-18,-28,35,26,21),(-37,63,-57,-31,12,-36));dot(14,-12,6);ripple(4,9,.73)
 elif tag=='fan':
  fan(0,-7,27);stroke((0,19),(2,42),w=6);stroke((-21,5),(3,-4),(9,-19))
  for i in range(5):petal(4,-1,i*pi*.4,13,6)
 elif tag in ('horse','hoof'):
  if tag=='horse':
   blob((-21,31),(-13,1),(-23,-8),(-37,-1),(-23,-26),(-13,-26),(-5,-38),(2,-28),(18,-24),(33,-7),(16,-9),(27,8),(9,4),(16,29),(2,14),(0,-6),(-6,16))
   stroke((-18,29),(4,14),t=.15)
  else:
   fan(0,-1,26,2.14,7.3,w=11)
   for d in (-1,1):
    stroke((16*d,4),(15*d,27),w=7);stroke((8*d,31),(24*d,31),w=5)
   for i in range(3):stroke((-8+8*i,-10),(-9+8*i,14),w=3,t=.3)
 else:raise KeyError(tag)
 return art
