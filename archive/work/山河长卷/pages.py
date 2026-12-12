"""The page turns, a paper suspension bridge rises, a brush completes the last two glyphs."""
from ink import *
from writing import letters,rub,stamp
from refrain import glint
from mountains import sky
from origin_dawn import dragon
def paper(c,t):
 sky(c,'dcac67','ffe7b2','f3bc68')
 for i in range(23):
  yy=83*i+9*sin(t+i*1.2)-27
  line(c,'b38453',.73,[(0,yy),(372,yy+4,714,yy-7,1680,yy+19)],.48)
 for i in range(185):
  x=(i*371)%1672;y=915*(i*3.6513%1)
  stroke(c,'996037' if i%3 else W,(x,y),(x+16+32*cos(42*i),y+2),.75+abs(sin(i)),0,.31)
def bridge(c,t,u):
 h=S(u,2.64,3.97);deck=91
 for i in range(43):
  line(c,'397776',1.12+(i%2),[(-716,128+i*5),(76,99+i*5+21*sin(i*18+t),317,148+i*5,702,95+i*4)],.53)
 for k in (-1,1):
  with at(c,343*k,deck,k,0,1):
   poly(c,'ba8052',[(-18,0),(-227*h,133*h),(-129*h,146*h),(35,0)],.39)
   # A cut-out tower rises perpendicular to the paper.
   with at(c,0,0,1,0,.026+h):
    for j in range(2):
     x=-32+j*64
     poly(c,'83311e',[(x-17,31),(x-11,-283),(x+12,-283),(x+17,59)])
     poly(c,'de4a23',[(x-14,19),(x-8,-276),(x+6,-281),(x+4,22)])
     stroke(c,'ffa94b',(x-8,-268),(x-14,18),3)
    for j in range(4):
     y=-31-73*j;box(c,'9d381c',-29,y,67,14)
    for j in range(30):
     q=j/30
     y=-264+215*sin(q*pi/2)
     stroke(c,'451f1e',(-687*q/2,0),(-687*q/2,y),1.89)
    line(c,'753023',6,[(0,-261),(-127,-105,-212,-45,-344,-47)])
    for j in range(14):
     q=j/14;y=-258+204*sin(q*pi/2)
     stroke(c,'5e2621',(265*q,0),(265*q,y),2)
    line(c,'863620',6,[(0,-259),(95,-130,192,-53,266,-48)])
 box(c,K,-623,77,1247,25);box(c,'a73b1e',-619,72,1238,8)
 for j in range(38):stroke(c,'cea464',(-617+32*j,99),(-586+32*j,78),2.1)
 if u>3.42:
  with at(c,-821+1512*S(u,3.42,5.84),51):
   poly(c,'f9efd6',[(-250,23),(-250,4),(-5,4),(53,24)])
   line(c,'163947',8,[(-231,12),(6,12)])
   stroke(c,R,(-211,17),(24,21),3)
 for j in range(4):
  x=-281+163*j+54*sin(2*j)
  with at(c,x,144+j*22,1-j*.14):
   poly(c,'224848',[(-21,3),(22,4),(35,-8),(-41,-11)])
   poly(c,'ad341e',[(-4,-81),(-28,-18),(-1,-12)])
   stroke(c,'482923',(0,3),(0,-84),2)
def book(c,t):
 u=t-266.48;page=S(u,1.23,3.23);out=S(u,4.79,6.25)
 sky(c,'24372d','133637','132329')
 for j in range(21):
  stroke(c,'367276',(-5,61*j),(1600,61*j-52),1.6,1,.5)
 with at(c,805,443,1.08+.72*exp(-3*u)+1.66*out,-.091+.168*page-.21*out):
  for d in (-1,1):
   with at(c,0,0,d,0,1):
    box(c,'111b1e',0,-291,686,641)
    box(c,'8d3926',0,-304,675,642)
    for j in range(8):
     shift=3*j
     poly(c,'c08b52',[(0,-291),(661-shift,-305-shift),(672-shift,301-shift),(0,336-shift)])
     stroke(c,'f5d184',(0,322-shift),(682-shift,297-shift),2,1)
    pagefill=grad(0,0,660,0,'b3713e',(0.12,'ffe8a7'),(.8,'f0d194'),'ffebbf')
    poly(c,pagefill,[(0,-309),(159,-359,319,-291,644,-329),(648,274),(447,315,233,258,0,308)])
    line(c,'b54227',2.1,[(29,276),(31,-277),(604,-289),(612,247),(31,274)])
  if page<1:
   for i in range(17):
    x=563-i*67
    for j in range(22):
     if abs(x)<121:continue
     yy=-237+j*22
     stroke(c,'855326',(x,yy),(x+21+10*cos(i*91+j),yy),4,1,.63)
     stroke(c,'8d6339',(x+4,yy-3),(x+15,yy+3),1.8,1,.83)
   letters(c,'上下五千年',286,-8,96,D,0,vertical=True,edge=.72)
   letters(c,'山河长卷',-257,-19,99,'613a22',0,vertical=True,edge=.5)
   stamp(c,'乾坤',-391,171,39)
  if page>0:
   with at(c):
    c.rectangle(650-1316*page,-380,1350*page,721);c.clip()
    box(c,'f5db9d',-638,-294,1276,567)
    for j in range(27):
     x=-504+40*j;hz=52+67*cos(j*7.36)
     box(c,'bc9459',x,80,33,-hz-76,.56)
     stroke(c,'a98855',(x,63),(x,6-hz),3)
    bridge(c,t,u)
   if page<1:
    a=sin(page*pi);x=640-1280*page
    poly(c,grad(x-109,0,x+62,0,'9b542a','ffe6ad','be8344'),[(x,-323),(x-134*a,-351-87*a),(x-154*a,233-26*a),(x,292)])
    line(c,'f8e0a7',4,[(x,-321),(x,295)])
  if out<.32:birds(c,1.3*t,482-172*u,-164+48*cos(u),.8,7,D)
 if u>4.87:
  v=S(u,4.87,6.21)
  for i in range(12):
   x=1594-1684*v**(1+i*.07)
   stroke(c,'7b3e21',(x,-121),(x-59,932),22,1,.19)
  with at(c,1589-1710*v,0,1,.043):
   box(c,grad(0,0,790,0,'b8713c','f1c284','ffdead'),0,-172,2000,1295)
   box(c,'ffe0a0',13,-144,9,1283)

def hand(c,t,x,y,a,z):
 with at(c,x,y,z,a):
  # Horsehair, ferrule, bamboo handle, fingers in the three-finger grip.
  poly(c,'100f13',[(0,0),(-22,-39,-38,-54,-24,-136),(22,-136),(26,-71,17,-51,0,0)])
  for j in range(17):stroke(c,'6f4c2e',(-20+j*2,-119),(-8+6*sin(j),-20-j*2),1.2)
  box(c,'19181a',-23,-707,47,587)
  box(c,grad(-17,0,19,0,'421f1a','d89c4c','63381d'),-19,-714,38,554)
  for i in range(4):box(c,'ffdb77',-25,-141-i*10,49,3)
  stroke(c,Y,(4,-718),(4,-178),3,1)
  poly(c,'14282b',[(212,-426),(449,-627),(1676,-724),(1941,473),(766,182),(305,-112)])
  poly(c,'255454',[(248,-408),(493,-436),(1583,-148),(1034,58),(675,14),(355,-174)])
  poly(c,'a04629',[(37,-343),(196,-411),(332,-289),(276,-131),(125,-166),(23,-252)])
  poly(c,'f4ad65',[(45,-361),(174,-408),(314,-319),(297,-179),(189,-159),(127,-236),(37,-257)])
  poly(c,'bd6a37',[(73,-316),(174,-266),(212,-185),(171,-158),(62,-238)])
  for j in range(3):
   with at(c,70+j*19,-261+j*39,1,-.06-.063*j):
    poly(c,'8a3c2a',[(-32,-17),(50,-46),(114,-6),(89,35),(13,33),(-49,11)])
    poly(c,'f7b264',[(-31,-15),(55,-34),(97,-5),(81,29),(15,18),(-41,7)])
    stroke(c,'ffe29b',(-21,-8),(42,-22),9,.56)
  poly(c,'d98143',[(162,-396),(62,-331),(-48,-337),(-68,-296),(-55,-207),(-27,-213),(-23,-273),(84,-258),(157,-282)])
  poly(c,'ffc375',[(175,-397),(73,-349),(-36,-357),(-69,-327),(-61,-244),(-31,-243),(-18,-300),(81,-286),(159,-319)])
  poly(c,'ffc880',[(-38,-229),(-27,-246),(9,-252),(74,-276),(117,-245),(69,-216),(-12,-201)])
  line(c,'ac5236',4,[(-38,-229),(-15,-205),(31,-207),(70,-219)])
  oval(c,'ffe0a2',-9,-230,16,9)
  line(c,'f2d29a',39,[(219,-410),(323,-381),(284,-145)])
  line(c,'9e311a',26,[(244,-405),(334,-373),(295,-146)])
def stipple(c,t):
 for j in range(130):
  v=(t*.18+j*37.731)%1
  x=(.5+cos(j*83.4)*.52)*1600+77*sin(8*v)
  y=v*1020-60
  stroke(c,'bd8f46' if j%4 else 'e7b05a',(x,y),(x+4*sin(j),y+8*cos(j)),2+j%6,1,.35)
def inkcircle(c,x,y,r,start,sweep,amt,h):
 if amt<=0:return
 p=int(201*amt)
 def xy(j,dr=0):
  a=start+sweep*j/201
  return x+(r+dr)*cos(a),y+(r+dr)*sin(a)
 for j in range(p):
  w=.3+.7*sin(pi*(j+12)/228)
  stroke(c,h,xy(j),xy(j+1),w*(34+8*cos(j*.171)),1,.93)
 for d in (-26,-21,-18,12,18,20):
  if p>2:line(c,h,1.51,[xy(j,d+1.4*sin(j*.81+d)) for j in range(0,p,2)],.56)
def ending(c,t):
 if t<272.69:
  book(c,t);return
 u=t-272.69
 paper(c,t);stipple(c,t)
 v=S(u,.03,3.44)
 # Threads from many directions become a single stroke on the paper.
 if u<5.42:
  d=S(u,2.92,5.22)
  for k in range(28):
   pts=[]
   for j in range(37):
    x=-420+89*j-147*t%246
    y=420+(1-v)*19*(k-14)+116*sin(2.6*u+k*.32+x/298)*(1-v*.78)
    y+=62*sin(x*.005+u*2.5+k*.21)+d*(k-14)*36
    pts.append((x,y))
   line(c,('93251d','ca3421','cc8633','a82a1a')[k%4],2.5+11*(k%6==1),pts,(1-S(u,3.56,5.09))*.86)
  for j in range(83):
   q=(u*.57+j*.314)%1
   xx=1816*q-83
   yy=420+81*sin(xx*.005+u*2.5)+117*sin(j*17+xx*.006)*(1-v+.16)
   stroke(c,Y,(xx,yy),(xx-17,yy+8*cos(5*q)),2.2+j%3,0,.83*(1-d))
 # The shoulder of the stroke is the optical centre, with the last accent at 278.53.
 lock=S(t,279.73,281.46)
 if lock<1:
  with at(c,800,401,1.01+.13*S(t,275.31,278.81)-.43*lock):
   c.push_group()
   inkcircle(c,0,0,303,-2.37,5.93,S(t,275.41,277.27),'a8291c')
   if t>276.5:
    spin=S(t,276.52,278.51)
    with at(c):
     c.rectangle(-510,-292,1055*spin,628);c.clip()
     letters(c,'乾坤',2,7,389,'131f22',0,edge=2,space=1.014)
   if t>278.29:
    p=S(t,278.29,278.67)
    line(c,D,15,[(-249,158),(73,199,295,163,364+226*p,117-36*p)])
    for i in range(24):
     v=i/23
     stroke(c,D,(237,156+v*18),(357+p*(207+77*sin(i)),119-34*p+9*sin(i*41)),1.2)
   if t>278.54:stamp(c,'山河',450,27,39,S(t,278.54,278.87))
   for j in range(87):
    a=TAU*(j*.38%1)
    q=S(t,278.34+j*.0018,278.94+.003*j)
    r=57+q*(346+231*sin(33*j)**2)
    if q>0:oval(c,D,1.22*r*cos(a),.67*r*sin(a),.21+6.1*abs(cos(j)),a=.76*q)
   c.pop_group_to_source();c.paint_with_alpha(1-lock)
  if 275.0<t<278.97:
   p=S(t,275.41,277.27);a=-2.37+5.93*p
   mx=800+336*cos(a);my=401+336*sin(a)
   q=S(t,276.52,278.51);w=S(t,277.06,277.41)
   x=L(mx,800+1112*(q-.5),w)+611*S(t,278.52,278.96)
   y=L(my,400+106*sin(7.5*pi*q),w)-693*S(t,278.49,278.97)
   hand(c,t,x+454*(1-S(t,275,275.44)),y-825*(1-S(t,275,275.44)),.41+.068*cos(t*7),1.39-.41*S(t,275.3,276.64))
 if lock>.02:
  with at(c,800,409,.938+.055*S(t,280,286)):
   c.push_group()
   for k in (0,1):
    with at(c,0,0,.855,.21+t*.071+k*pi):dragon(c)
   inkcircle(c,0,0,272,-2.4,TAU-.08,S(t,279.92,281.41),'b93820')
   letters(c,'上下五千年',0,-1,217,D,0,space=.98,edge=1.2)
   stamp(c,'山河',576,39,38,S(t,280.42,281.61))
   c.pop_group_to_source();c.paint_with_alpha(lock)
  credits=S(t,281.08,282.48)
  letters(c,'词曲  编曲  演唱',800,777,31,'6e422a',1,space=1.05,op=credits)
  letters(c,'小少焱',800,838,49,D,0,space=1.15,op=credits)
