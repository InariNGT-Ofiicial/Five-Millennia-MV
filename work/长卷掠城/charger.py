"""Chestnut courser for the low pass across the avenue. Hip origin at the saddle.
The poll is shared by the neck, bridle and reins; no pasted animal sprite."""
from ink import *
INK='111922'
TAR='212428'
G='e59a39'
LIGHT='fff1ae'
TAN='b54620'
BROWN='622217'
RED='ab2516'

def stud(c,x,y,r):
 oval(c,INK,x,y,r*1.16);oval(c,G,x,y,r)
 oval(c,LIGHT,x-r*.18,y-r*.31,r*.6)

def advect(base,u,v,ang):
 x,y=base
 return x+u*cos(ang)-v*sin(ang),y+u*sin(ang)+v*cos(ang)

def gallop(c,t,beat,pace):
 # The withers lift first. The poll rolls down and reaches forward in suspension.
 bob=sin(beat-.59)
 px=596+25*cos(beat-.34)+41*pace
 py=-284+34*bob+13*cos(2*beat+.7)+35*pace
 tilt=.112*sin(beat-.91)+.056*pace-.055
 root=(px,py)
 def H(u,v):return advect(root,u,v,tilt)
 # Far rein and raised saddle blanket.
 line(c,INK,14,[(316,-156),H(-165,281)+H(70,275)+H(224,204)])
 poly(c,INK,[(-635,391),(-594,29,-457,-18,-277,12),(-102,44),(234,-75),(394,255)])
 poly(c,BROWN,[(-615,381),(-584,42,-430,7,-292,29),(321,91),(469,373)])
 poly(c,'194047',[(-387,13),(-307,-19),(24,-26),(240,43),(156,300),(-426,219)])
 line(c,G,15,[(-361,12),(-402,187),(143,262),(198,37)])
 for j in range(8):
  x=-373+j*68
  with at(c,x,128+(x+373)*.136,.89,.13):
   poly(c,G,[(0,-32),(27,0),(0,37),(-27,0)])
   poly(c,'a43321',[(0,-18),(15,0),(0,22),(-15,0)])
 # Wind through the mane. Each lock trails the moving crest, at a different phase.
 for layer in range(2):
  for i in range(12):
   a=i/12
   x=L(196,px+21,a);y=L(-18,py-17,a)-83*sin(pi*a)
   b=34*sin(beat*1.41+5*a)+19*cos(beat-.21*i)
   length=120+139*a+37*layer+24*cos(i*9.4)
   wave=-94+22*layer+11*sin(i*7.9)
   poly(c,INK,[(x+25,y+68),(x-33,y+wave,x-length*.44,y+wave-b,x-length-12,y+wave*.35+b),(x-length*.54,y-19+b,x-74,y+25,x-26,y+87)])
   line(c,'824025' if (i+layer)%2 else 'ad5c24',3,[(x,y),(x-80,y+wave,x-length*.64,y+wave-b,x-length-6,y+wave*.35+b)])
 # Sloping neck.
 outline=[(79,212),(148,-1,px-238,py-129,*H(35,-22)),H(97,127),H(-41,211)+(606,246)+(363,351)]
 poly(c,INK,outline)
 poly(c,grad(193,-233,398,90,'f38a32',TAN,'862a19','411b1b'),[(112,199),(167,-2,px-212,py-102,*H(40,-6)),H(79,130),H(-34,188)+(581,235)+(340,324)])
 poly(c,TAR,[H(7,32),H(46,128),H(-117,159)+(503,138)+(378,192)])
 poly(c,'d76425',[(263,85),(328,-88,px-200,py+39,*H(33,27)),(px-163,py+78,463,105,353,187)])
 line(c,'ffa442',5,[(180,49),(261,-109,px-181,py-55,*H(12,-9))])
 # Locks whip over the crest, occluded by the helmet but ahead of the shoulder.
 for i in range(7):
  u=i/7
  x0=px-33-189*u;y0=py-24+98*u*u
  wind=sin(beat*1.32+u*5)
  with at(c,x0,y0,1-.45*u,-.31*u):
   poly(c,INK,[(0,14),(-103,-69+31*wind,-113,30+39*wind,-254,-10+48*wind),(-116,91+22*wind,-111,6+wind*40,-26,53)])
   line(c,'994323',4,[(1,15),(-99,-50+35*wind,-129,43+34*wind,-243,-6+50*wind)])
   line(c,G,2,[(-38,-3),(-109,-37+10*wind,-164,38+41*wind,-201,9+52*wind)])
 # Chest harness and chased medallions.
 for width,col in ((63,INK),(49,'bc6422'),(36,'0c3035')):
  line(c,col,width,[(223,-29),(331,45,394,111,464,281)])
 for j in range(7):
  a=j/7
  stud(c,242+213*a+19*sin(pi*a),-17+208*a+68*a*a,9)
 with at(c,px,py,1,tilt):
  for j,x in enumerate([54,-19]):
   with at(c,x,-18,.95,.24-.32*j+.12*sin(beat+j)):
    poly(c,INK,[(-18,43),(-55,-31,-19,-85,6,-133),(33,-92,31,-10,27,14)])
    poly(c,'ce602c',[(-14,15),(-33,-31,-9,-89,5,-118),(16,-57),(10,-18)])
    line(c,'fbd673',4,[(4,-125),(25,-62),(23,-15)])
  # Planes from forehead to muzzle, and a broad white blaze.
  poly(c,INK,[(-42,-13),(37,-51),(129,-17),(167,53),(320,191),(323,238),(281,273),(246,266),(211,247),(174,218),(43,183),(-25,147),(-51,74)])
  poly(c,grad(36,23,175,139,'c85829','a13218','50201b'),[(-33,-9),(38,-39),(121,-9),(150,54),(304,198),(216,222),(180,196),(46,163),(-12,137),(-39,63)])
  poly(c,'ed7930',[(38,-32),(118,-9),(166,72),(294,197),(233,204),(135,100),(52,22)])
  poly(c,'7f281c',[(5,35),(51,64),(86,155),(40,145),(-9,118)])
  poly(c,'fff1b2',[(71,-27),(123,-13),(158,54),(312,191),(282,203),(221,143),(193,135),(161,83),(124,34)])
  poly(c,INK,[(243,162),(294,171),(320,198),(320,237),(283,258),(220,228)])
  poly(c,'8b3321',[(235,198),(249,159,293,170,312,208),(291,237),(265,227)])
  oval(c,INK,275,201,20,14);line(c,'ffcc6c',4,[(251,199),(264,170,298,191,298,205)])
  line(c,'dca455',4,[(228,233),(280,250),(317,226)])
  line(c,LIGHT,4,[(60,-37),(122,-12),(165,53),(321,194)])
  # Eye and swept brow.
  poly(c,INK,[(40,22),(101,13),(146,46),(123,69),(91,58)])
  poly(c,'ffdfa0',[(77,35),(112,31),(133,47),(114,52),(98,51)])
  oval(c,'100e13',110,41,10);oval(c,'fff1ca',115,37,4)
  line(c,G,4,[(46,14),(105,5),(140,31)])
  # Lacquer leather and two circular gilt buckles.
  for path0 in [[(-11,-24),(6,101),(38,157)],[(0,19),(78,-8),(133,13)],[(20,100),(210,213)],[(161,203),(239,121)]]:
   for width,hue in ((25,INK),(18,G),(11,RED)):
    line(c,hue,width,path0)
  for x,y,r in [(9,94,31),(20,15,19),(200,167,17)]:
   oval(c,INK,x,y,r+3);oval(c,G,x,y,r);oval(c,RED,x,y,r*.77)
   for j in range(8):stud(c,x+r*.76*cos(j*pi/4),y+r*.76*sin(j*pi/4),r*.125)
   stud(c,x,y,r*.37)
  for i in range(4):
   b=8*sin(beat+i*.56)
   poly(c,'192229',[(23,-18),(63,-74+b,115,-52+b,166+i*7,-12+i*9),(113,-35+b,82,-11+b,71,-11)])
  oval(c,INK,210,221,29);oval(c,G,210,221,22);oval(c,INK,210,221,15)
  line(c,LIGHT,4,[(193,219),(200,199,211,198,222,203)])
 return H(210,221)

def bridle(c,a,b,beat):
 x,y=a;u,v=b
 for j in [1,0]:
  fold=(33+22*sin(beat+.35*j)+j*30)
  pts=[a,(x+99,y+20+fold,u-161,v+25+fold,u,v)]
  line(c,INK,15,pts);line(c,'d8994a' if j else 'fcce6c',4,pts)
