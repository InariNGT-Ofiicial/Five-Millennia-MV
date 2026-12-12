"""Profiles of fictional observers. Each has a different cut line and movement."""
from ink import *
def witness(c,t,id,turn,blink=0):
 old,young,yue,worker,scribe,clerk,spirit=[id==n for n in range(7)]
 h=['ede3b3','182329','211c1e','291f20','2c3132','172328','201d26'][id]
 skin=['d8995b','ffd582','d78543','d8793a','d19863','f7bf69','ffe2a2'][id]
 high=['fad89b','ffefb7','f8b964','ffb759','faf1bb','ffe299','fff4c2'][id]
 coat=['4a534a','763127','17424b','643221','393545','245450','8a2721'][id]
 trim=['e3c68b','df9d59','c56939','e2a64b','bb7972','ced798','edc974'][id]
 w=[102,89,112,108,98,101,89][id]
 eye=[-26,-33,-38,-24,-23,-31,-31][id]
 tip=[121,110,143,126,120,119,106][id]
 jaw=[79,81,105,109,97,97,74][id]
 bottom=[84,51,74,65,88,75,62][id]
 a=turn+.03*sin(5*t+id)
 # Hair, nape and crossed collars remain connected at the ear.
 poly(c,'90432d',[(-108,134),(-48,-56),(36,-5),(22,97),(67,191),(-55,201)])
 poly(c,skin,[(-71,96),(-45,6),(17,25),(31,105),(13,123)])
 if spirit:
  poly(c,h,[(-63,-123),(-248,-78,-79,141,-277,302),(-39,231,-31,39,-8,8)])
  for j in range(10):
   line(c,h,3.3-j*.19,[(-72,-37),(-139,23,-20,111,-339-j*7,211+56*sin(t*3+j*.2))])
 if old:
  poly(c,h,[(-75,-66),(-129,35,-91,53,-157,129),(-27,92),(7,-46)])
 # A coarse coat on the labourer, broad brocade on the merchant.
 b=36 if worker else 0
 poly(c,D,[(-87,63),(-241-b,124),(-365-b,488),(161,481),(120,196),(39,91),(-14,141)])
 poly(c,coat,[(-77,81),(-237-b,135),(-313-b,419),(82,471),(114,192),(34,99),(1,129)])
 poly(c,'131f25',[(-161,136),(-54,87),(58,191),(-95,344),(-256,416)])
 poly(c,coat,[(-112,107),(-172,158),(-231,354),(-112,249),(-15,194)])
 poly(c,trim,[(32,84),(72,119),(7,238),(-16,191)])
 poly(c,h if worker else D,[(-114,77),(-72,52),(54,184),(105,347),(18,216)])
 line(c,trim,7,[(-116,79),(6,211),(84,343)])
 for i in range(12):
  stroke(c,trim,(-147+i*5,139),(-221+9*i,269+18*cos(i*.49)),1.8)
 if yue or scribe:
  for i in range(11):
   with at(c,-67+i*11,80+i*13,.8,.81):
    line(c,Y,2,[(-7,-7),(7,-7),(7,7),(-7,7),(-7,-3),(3,-3),(3,3)])
 if worker:
  for j in range(4):line(c,'c17c44',5,[(-221,142+10*j),(-148,152+10*j),(-89,237+12*j)])
 with at(c,0,0,1,a):
  outline=[(-37,13),(-61,-86),(10,-133),(w-23,-109),(w,-65),(w-4,eye-13),(w-1,eye-4),(tip,3),(tip-5,11),(jaw+5,15),(jaw+10,24),(jaw+4,31),(jaw+7,38),(jaw+4,bottom-14),(jaw-9,bottom),(jaw-27,bottom-1),(25,47),(3,23)]
  if spirit: outline=[(-34,13),(-32,-94),(-9,-135),(51,-111),(87,-83,92,-49,86,-37),(87,-24),(106,4),(103,8),(89,11),(87,21),(82,23),(84,31),(79,34),(78,60,71,65,56,59),(22,43),(5,19)]
  poly(c,skin,outline)
  line(c,D,2.5,outline)
  poly(c,'ad542f',[(-49,-58),(-10,-94),(48,-95),(13,-51),(31,-2),(19,8),(33,43),(3,24)])
  poly(c,high,[(33,-84),(w-19,-100),(w-3,-60),(w-21,-45),(44,-54)])
  poly(c,high,[(32,1),(65,eye+14),(w-4,eye+9),(jaw-13,33),(67,34)])
  poly(c,'b96031',[(33,eye-15),(w-2,eye-18),(w-9,eye+11),(48,eye+3)])
  poly(c,'b75d38',[(w-10,eye-7),(tip-3,4),(w-6,7)])
  stroke(c,high,(w-3,eye-7),(tip,4),3.7)
  stroke(c,'592219',(tip-8,9),(tip-29,4),3.8)
  # Eyelids and wrinkles have their own tilt, lashes and catchlights.
  with at(c,w-31,eye,1,[-.03,-.14,.26,.21,-.24,.09,.1][id]):
   opening=[.42,1,.78,1.08,.46,.74,0][id]*(1-blink)
   poly(c,'fff1b8',[(-25,0),(10,-9*opening),(19,0),(8,4*opening)])
   if opening>.11:
    oval(c,D,5,-1*opening,5,7*opening);oval(c,W,7,-3*opening,1.3)
   line(c,D,2.8,[(-28,-2),(-8,-5*opening-1),(18,0)])
   if spirit:stroke(c,D,(-8,-1),(-38,-7),4)
   else:line(c,'7c392b',1.3,[(-18,6),(-7,8),(5,6)])
   poly(c,h,[(-44,-11),(-18,-21),(17,-14),(25,-8),(9,-9),(-19,-13)])
   if old or scribe:
    for i in range(3):stroke(c,'904833',(-22,6+i*4),(-47,11+i*7),2)
    line(c,'984a2a',1.8,[(-24,-25),(4,-29),(21,-27)])
  if spirit:
   poly(c,'b22820',[(64,22),(87,17),(86,24),(80,32)])
   oval(c,R,72,-54,3,6)
  else:
   line(c,'712b21',3,[(jaw-24,29),(jaw-4,25),(jaw+7,26)])
   stroke(c,high,(jaw-11,35),(jaw+1,34),3)
  # Distinct jaw masses and loose whiskers.
  if old or yue or scribe:
   d=196 if old else 129 if scribe else 78
   col=h if not scribe else '534d42'
   poly(c,col,[(13,19),(jaw-14,58),(jaw+7,45),(jaw+3,91),(jaw-23,54+d),(24,97)])
   for j in range(15):
    x=28+(jaw-29)*j/15
    line(c,'a77b46' if old else 'ad8153',1.5,[(x,47+17*sin(j*.22)),(x-12,82,x+22*cos(t*4+j*.6),64+d*.72,x+18*sin(j),58+d*.94)])
   poly(c,col,[(jaw+9,16),(jaw-5,13),(jaw-48,16),(jaw-59,49),(jaw-28,22)])
  elif worker:
   for j in range(13):stroke(c,D,(16+j*5,28+22*sin(.15*j)),(23+j*6,54+13*sin(.12*j)),3)
  elif clerk:
   line(c,D,4,[(108,19),(86,9),(51,29)])
   poly(c,D,[(65,66),(101,51),(91,112)])
  # Hairlines and silhouettes.
  poly(c,h,[(-6,8),(-49,61,-142,-79,-55,-121),(19,-157,57,-137,w-12,-80),(34,-65),(14,-31),(7,9)])
  for i in range(8):line(c,'ba904e',1.1,[(-79,-56-i*6),(-73,-137,-16,-123-i*3,57,-87-i*2)])
  oval(c,skin,-4,-3,16,23);line(c,'a34e30',2.1,[(-13,0),(-15,-25,4,-13,0,7)])
  if old:
   oval(c,h,-35,-139,57,41)
   stroke(c,D,(-93,-125),(6,-137),12);stroke(c,F,(-121,-129),(57,-137),4)
  elif young:
   poly(c,D,[(-59,-121),(-31,-179),(21,-162),(45,-105)])
   for i in range(3):stroke(c,Y,(-45,-156+i*10),(8,-136+i*10),2)
   streamer(c,-44,-114,166,17,t,P,1,41)
  elif yue:
   poly(c,D,[(-107,-87),(-91,-158),(-131,-233),(-6,-178),(48,-121),(69,-72)])
   for i in range(4):
    line(c,Y,1.3,[(-102,-182+i*15),(-39,-150+i*12),(36,-108+i*8)])
   poly(c,'996532',[(-88,-104),(-9,-137),(62,-85),(-24,-98)])
  elif worker:
   oval(c,h,-62,-128,38,27)
   streamer(c,-86,-79,214,20,t,R,1,67)
   streamer(c,-86,-82,171,14,t,P,2,95)
   poly(c,R,[(-103,-82),(9,-114),(91,-91),(98,-68),(13,-86),(-85,-51)])
   for i in range(5):stroke(c,h,(41+i*9,-88),(54+i*9,-59+8*sin(i)),5)
  elif scribe:
   oval(c,'252b2e',-43,-108,55,56)
   stroke(c,'ffe09f',(-96,-142),(5,-91),6)
   line(c,'54463a',4,[(-5,-27),(17,-64),(27,-32),(13,-1)])
  elif clerk:
   poly(c,D,[(-82,-83),(-106,-168),(-13,-139),(18,-181),(58,-98)])
   for j in range(6):stroke(c,Y,(-76+18*j,-142),(-56+16*j,-99),1.8)
   box(c,R,-74,-123,127,16)
   oval(c,Y,14,-112,13)
  else:
   oval(c,h,-38,-114,72,68);oval(c,h,-93,-156,38,42)
   poly(c,h,[(63,-91),(52,-88,19,-54,-4,-15),(-7,-53)])
   for j in range(9):
    line(c,'b28145',1.2,[(-106+j*4,-121),(-121,-179,-20,-189,43,-107-j)])
   line(c,Y,4,[(-128,-143),(-78,-133),(51,-149)])
   for j in range(5):
    x=-105+j*16
    oval(c,R,x,-143+7*cos(j),10,8);oval(c,Y,x,-143+7*cos(j),4)
    line(c,F,1.5,[(x,-141),(x-7+5*sin(3*t),-14-14*j)])
    oval(c,F,x-7+5*sin(3*t),-14-14*j,4)
   oval(c,F,-4,19,5)
   line(c,Y,2,[(-4,18),(-2-9*sin(4*t),67)])
   oval(c,R,-2-9*sin(4*t),68,4,11)
F='ffdb86';P='a02b18'
