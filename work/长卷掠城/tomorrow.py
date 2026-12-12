"""The river sun becomes the boss of a bronze mirror. Its glint lands in a street."""
from ink import *
from mountains import sky,sun,water,skiff
from origin_dawn import dragon
from writing import letters,stamp
from refrain import glint
from functools import lru_cache
def ring(c,r,col,w=2,a=1):
 c.arc(0,0,r,0,TAU);tint(c,col,a);c.set_line_width(w);c.stroke()
@lru_cache(1)
def casting():
 f=cairo.ImageSurface(cairo.FORMAT_ARGB32,1280,1280);c=cairo.Context(f);c.translate(640,640);c.scale(1.31,1.31)
 oval(c,'162022',0,0,469);oval(c,'a57b47',0,0,460)
 oval(c,'173637',0,0,449);oval(c,'93aa77',0,0,354)
 oval(c,'214541',0,0,343);oval(c,'1a2829',0,0,256)
 for r in (446,439,421,349,340,262,252,206,192,101,79,61):ring(c,r,Y,2.2)
 for i in range(120):
  with at(c,0,0,1,TAU*i/120):
   stroke(c,'c1c583',(0,-408),(0,-438),3 if i%5 else 7,1)
   oval(c,'cb9150',0,-243,4.3)
   if i%2:poly(c,'c28b43' if i%3 else '527e6d',[(0,-197),(-11,-177),(0,-153),(11,-177)])
 for j in range(12):
  with at(c,0,0,1,j*TAU/12):
   oval(c,'265951',0,-298,43,34)
   line(c,Y,3,[(-73,-311),(-42,-341,-51,-261,-15,-270),(31,-266,60,-337,73,-311)])
   letters(c,'夏商周秦汉晋隋唐宋元明清'[j],0,-301,47,'ffe3a0',1,edge=1)
   poly(c,'ab5431' if j%3==0 else 'ab854a',[(0,-188),(32,-109),(11,-114),(0,-73),(-11,-114),(-32,-109)])
   line(c,W,1.8,[(-21,-116),(0,-172),(23,-116)])
   oval(c,'112326',0,-134,6)
 for j in range(2):
  with at(c,0,0,1,.64+j*pi):dragon(c)
 oval(c,grad(-45,-72,23,41,'ffd17b','877141','122427'),0,0,65)
 ring(c,64,'ffd781',2.5)
 return f
def bronze(c,t):
 u=t-248.10;a=S(u,0,1.52);sp=S(u,1.36,4.12);h=S(u,4.44,5.91)
 sky(c,'123046','fde3a1','cf8a43')
 z=1.1-.42*a+sp*.39+h*3.84
 if u<.76:
  from tide import flight
  flight(c,248.099)
 box(c,'101f23',0,0,1600,900,S(u,.04,.72))
 for j in range(18):
  v=(j*5.084+.17*u)%1
  x=800+(1.05-v)*1389*cos(j*72+u*.2);y=413+(1.05-v)*816*sin(j*72+u*.2)
  oval(c,Y,x,y,3+4*(1-v),a=.23)
 for i in range(4):clouds(c,t,-174*u+137*i,138+i*223,.8,'88a377',.25,61+i)
 with at(c,830-30*a,378+45*a,z,-.15+.6*sp+.45*h,z*(1-.21*sin(sp*pi))):
  with at(c,0,0,1,.08+3.2*S(u,.23,4.83)+.56*u):
   c.set_source_surface(casting(),-640,-640);c.paint_with_alpha(S(u,.03,.5))
  if a<1:
   with at(c,0,0,1):
    c.push_group();sun(c,0,0,276-207*a,True,t);c.pop_group_to_source();c.paint_with_alpha(1-S(u,.35,1.45))
  glint(c,-12,-28,34+151*bell(u-1.58,.24)+450*h)
 # Six shades of dyed silk follow the circumference, leaving the bronze through a diagonal.
 for j,col in enumerate(('257779','dca04d','e24d24','ffc95a','91211c','236367')):
  p=lin(u,1.58+.18*j,4.11+.17*j)
  if not 0<p<1:continue
  r=238+j*32
  loop=[]
  for i in range(60):
   v=i/59;ang=p*7.83+1.36-3.7*v*sin(p*pi)
   loop.append((800+r*cos(ang),420+.93*r*sin(ang)))
  for i,(x,y) in enumerate(loop[:-1]):stroke(c,col,(x,y),loop[i+1],2+32*sin(i/59*pi)*sin(p*pi),1,.95)
 if u>4.15:
  a=S(u,4.15,5.93)
  for j in range(16):
   s=j%2*2-1
   with at(c,800,424,1,.19*j+u*.29):
    poly(c,('ab291a','e4a34d','ebc074','bd421a')[j%4],[(1598*(1-a),0),(1773,0),(1804,241+527*a),(1430*(1-a),419*a)],a)
  box(c,'ffce7a',0,0,1600,900,a**4)
 flecks(c,t,136,0,74)
def house(c,x,y,z,bays=4):
 with at(c,x,y,z):
  w=bays*51+10
  box(c,'e6d9ab',-w,-223,2*w,222)
  box(c,'a39275',-w,-104,2*w,104)
  for j in range(bays*2):
   xx=-w+j*51+8
   box(c,'352821',xx,-178,46,63);box(c,'b88947' if j%3 else '724421',xx+5,-171,35,51)
   for k in range(4):stroke(c,'4b3228',(xx+8+k*9,-178),(xx+8+k*9,-117),3,1)
   box(c,'543a2c',xx+5,-78,47,78)
   for k in range(3):box(c,'ab6331',xx+9+k*12,-68,6,51)
  box(c,D,-w-5,-113,w*2+10,17)
  for h in (0,1):
   e=-196+h*107
   poly(c,'1a302f',[(-w-24,e),(-w+37,e-44),(-.16*w,e-45),(w-33,e-46),(w+27,e),(w+11,e+15),(-w-10,e+15)])
   for j in range(-int(w)-9,int(w)+9,9):
    stroke(c,'648077' if j%4 else 'baa77a',(j*.81,e-43),(j,e+3),2,1)
   stroke(c,'789687',(-w-15,e+2),(w+23,e+2),4,1)
  for d in (-1,1):
   with at(c,d*w,0,d,0,1):
    poly(c,'ece2b9',[(0,-12),(-19,-266),(-10,-293),(12,-293),(19,-228),(42,-221),(51,-166),(51,0)])
    line(c,'1c2e32',8,[(-29,-279),(-5,-302),(32,-291)])
    line(c,D,7,[(3,-239),(41,-220),(62,-212)])
  stroke(c,K,(-w-31,0),(w+47,0),13,1)
@lru_cache(1)
def village():
 f=cairo.ImageSurface(cairo.FORMAT_ARGB32,2820,984);c=cairo.Context(f)
 for j in range(12):
  house(c,j*243+94,469-41*cos(48*j),.74+.28*sin(j),3)
 for j in range(8):
  house(c,j*416,568,.78+.24*cos(j*31),5)
 return f
def willow(c,x,t,s):
 with at(c,x,0,s):
  line(c,'172c2a',37,[(-31,-18),(96,25,216,134,376,69)])
  for j in range(48):
   xx=9*j;yy=39+76*sin(j*.046)
   dx=27*cos(t*2+j*.174)
   h=102+162*cos(j*44)**2
   line(c,'223b35',1.92,[(xx,yy),(xx-29,yy+51,xx,yy+89,xx+dx,yy+h)])
   for i in range(8):
    q=i/8;stroke(c,'598059' if j%2 else '224939',(xx+dx*q,yy+h*q),(xx+dx*q-15+cos(i)*17,yy+h*q+33),7.4)
def polite(c,x,y,z,t,young):
 p=S(t,255.18,255.73)*(1-S(t,255.89,256.53))
 with at(c,x,y,z if young else -z,0,z):
  poly(c,D,[(-48,-108),(11,-112),(35,-7),(81,0),(-14,0),(-87,-4),(-88,-25)])
  with at(c,0,-89,1,.06+p*(.52 if young else .19)):
   col='972f20' if young else '25514d'
   poly(c,col,[(-54,45),(-66,-59),(-18,-101),(14,-90),(79,42)])
   oval(c,'f2b164',15,-117,37,42)
   poly(c,D,[(-38,-84),(-46,-144),(3,-173),(54,-148),(61,-123),(25,-124),(2,-92)])
   if young:
    for i in (-1,1):oval(c,D,i*27,-155,14)
    streamer(c,-32,-148,47,6,t,R,1,44)
   else:
    poly(c,'d1c892',[(16,-103),(50,-109),(67,-26),(36,-50)])
    line(c,'774b28',7,[(75,93),(76,-34),(92,-47)])
   line(c,Y,3,[(-19,-92),(9,-46),(31,-82)])
   stroke(c,D,(30,-115),(51,-115),4)
   with at(c,-11,-67,1,-.16-.34*p):
    line(c,'e28c45',17,[(64,26),(109,13)])
    poly(c,'c74623' if young else '397366',[(-17,-6),(6,-21),(46,2),(76,-9),(101,42),(75,65),(-7,39)])
    stroke(c,Y,(75,-5),(98,42),3.6,1)
def hometown(c,t):
 u=t-254.06;v=S(u,.29,3.06);px=301*u
 sky(c,'61968c','f9d994','caa455')
 for j in range(4):clouds(c,t,132*u-221*j,143+j*52,.59,W,.25,45+j)
 c.save();c.set_source_surface(village(),-px*.32-15,-48);c.paint();c.restore()
 water(c,t,1251,514,931)
 for j in range(6):
  x=283*j+231-124*u
  skiff(c,t,x,606+79*cos(49*j),169,j%3==0)
 with at(c,1146-690*v,697-46*v,1.21+.47*v):
  poly(c,'324940',[(-1140,-33),(-430,-66),(-293,-74,105,-246,341,-83),(976,-45),(1162,110),(261,102),(192,-203,-148,-176,-221,147),(-782,144)])
  line(c,'cabf86',29,[(-936,-28),(-353,-59),(-68,-171,167,-197,339,-73),(876,-41)])
  line(c,'efe1ab',8,[(-261,121),(-121,-213,181,-203,231,87)])
  for i in range(-10,11):
   x=i*52;y=-155+.000693*min(146000,x*x)
   stroke(c,'736449',(x,y+22),(x,y-31),9,1)
   oval(c,'c3aa6a',x,y-31,7)
  polite(c,-71,-151,.54,t,True);polite(c,83,-137,.722,t,False)
 willow(c,220-317*u,t,1.13);willow(c,1397-278*u,t+.36,.94)
 birds(c,1.73*t,1509-u*314,142+24*cos(u),1,10)
 if u<.29:box(c,'ffce7a',0,0,1600,900,1-S(u,0,.29))
 if u>2.89:
  p=S(u,2.89,4.31)
  cut=1734-1970*S(u,3.09,3.76)
  with at(c):
   c.rectangle(cut,0,2332,918);c.clip()
   sky(c,'175569','e0e7ba','eab261')
   for i in range(3):clouds(c,t,84*u+217*i,119+129*i,.92,'fbeec9',.5,86+i)
   for i in range(41):
    q=sin(i*74);x=(94*i+(u-3)*71)%1965-162;hh=241+147*q+51*cos(127*i)
    box(c,'518082' if i%2 else '789182',x,600-hh,97,hh+116)
    box(c,'a2ac86',x,600-hh,19,hh+96)
    for j in range(8):stroke(c,'d8bb85',(x,620-hh+12*j),(x+82,620-hh+12*j),3)
   water(c,t,900,614,915)
   box(c,'103540',-24,643,1770,76)
   box(c,'d3b180',-24,649,1770,14)
   for j in range(6):
    x=(j*451+t*376)%2430-367
    poly(c,'172c32',[(x,695),(x+148,695),(x+123,747),(x+113,939),(x+45,925),(x+29,740)])
    stroke(c,'658980',(x+32,710),(x+64,907),17)
   for j in range(4):stroke(c,'354f4e',(-50,152+j*19),(1661,152+j*19),3)
  for i in range(1):
   x=cut
   box(c,'143338',x-83,0,134,910);box(c,'668e7d',x-77,0,11,910)
   stroke(c,'143338',(x,0),(x+570,931),21,1)
  with at(c,2343-2620*p-917*S(u,4.09,6.19),502,1):
   poly(c,'eee5c6',[(423,-213),(315,-212,104,-106,-88,0),(-215,64,-47,143,448,174),(3108,185),(3108,-223)])
   poly(c,'203d47',[(552,-186),(314,-172),(24,-21),(412,-46),(3021,-51),(3012,-184)])
   for j in range(14):
    box(c,'5d9290',495+j*159,-159,129,84)
    poly(c,'84b5a9',[(494+j*159,-159),(585+j*159,-159),(519+j*159,-77),(494+j*159,-77)])
   poly(c,R,[(182,92),(314,78),(3108,56),(3108,84),(361,93)])
   for j in range(8):stroke(c,'a4af98',(71,34+j*3),(1776,22+j*6),1.7)
   glint(c,201,19,65+44*sin(u*6.2))
  if u>3.52:
   for j in range(2):
    xx=(j*1340+u*1721)%2680-404
    stroke(c,'153331',(xx,-170),(xx+31,975),41,1)
    stroke(c,'162f36',(xx+8,168),(xx+271,-91),9,1)
   for j in range(8):
    y=643+18*j
    stroke(c,'59746b',(0,y),(1683,y),4,1)
  box(c,'0d2128',0,0,1600,900,S(u,5.94,6.29))
def draw(c,t):
 if t<254.06:bronze(c,t)
 elif t<260.33:hometown(c,t)
 else:
  from dawnpaper import finale
  finale(c,t)
