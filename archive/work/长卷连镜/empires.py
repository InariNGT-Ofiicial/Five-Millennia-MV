"""烽烟、竹简、车辙、江流、丝路和一盏酒。每场由绝对时间独立寻址。"""
from ink import *
from mountains import *
from palace import hall,walker,terrace
from writing import letters,stamp,inscription
from empires_faces import witness
import empires_roles as cast
import empires_duel as duet
import empires_track as track
import empires_storm as pursuit
import empires_places as place
import empires_night as night
import empires_sky as chart
from refrain import glint
from verses import bristle
from empires_ridge import battlements,gallop,frontier

B='101e25';P='cc3b22';F='f9d991'
def arc(c,x,y,r,w,h,op=1,a=0,b=TAU):
 c.new_path();c.arc(x,y,r,a,b);tint(c,h,op);c.set_line_width(w);c.stroke()
def glow(c,x,y,r,h,op):
 g=cairo.RadialGradient(x,y,1,x,y,r)
 for u,k in [(0,1),(.32,.67),(1,0)]:g.add_color_stop_rgba(u,*rgb(h),k*op)
 box(c,g,x-r,y-r,r*2,r*2)
def embers(c,t,n=61,x=800,y=810,d=1):
 for i in range(n):
  u=(i*.739+t*(.43+.25*cos(i*16)))%1
  xx=x+(811*cos(i*42)+u*117)*d+43*sin(8*u+i);yy=y-u*977
  stroke(c,F if i%3 else A,(xx,yy),(xx+12*sin(i),yy-7-u*14),1+i%4,0,1-u)
def banner(c,x,y,z,t,col=P,word=''):
 with at(c,x,y,z):
  poly(c,B,[(-6,0),(-2,-347),(4,-344),(8,0)])
  stroke(c,Y,(3,-1),(0,-347),2)
  oval(c,Y,0,-348,6)
  streamer(c,0,-329,251,143,t,col,x*.009,18)
  streamer(c,0,-341,359,15,t,col,x*.012,11)
  streamer(c,0,-190,300,12,t,col,x*.004,47)
  if word:letters(c,word,-80,-244+5*sin(3*t),96,W,0,edge=2)
def flame(c,x,y,r,t):
 glow(c,x,y-56*r,158*r,'f66219',.65)
 with at(c,x,y,r):
  for j,col in enumerate(('ae2216','ed4421','ffae35','fff4a5')):
   s=1-j*.215
   dx=42*sin(t*9+j)+18*sin(t*17)
   with at(c,0,0,s):
    poly(c,col,[(-31,0),(-65,-43,-29,-51,-51,-101),(-14,-76,-47,-116,dx,-176),(dx-12,-103,26,-141,15,-61),(45,-73),(25,-46,68,-27,26,0)])
def portrait(c,t,x,y,s,turn,mirror=1,woman=False,beard=False):
 role=(0 if mirror==1 else 1) if t<59.12 else 2 if t<66.93 else 3 if t<90 else 5 if t<106 else 4
 with at(c,x,y,s*mirror,0,s):
  witness(c,t,role,turn,bell(t%2.4-.3,.064))


# Fire on the ridge resolves into a library of upright bamboo strips.
def schools(c,t):
 if t<56.2:
  from guan import corridor
  corridor(c,t,flame,glow)
  embers(c,t,116)
  if t<55.59:return
 if t<59.12:
  q=t-56.2
  if q>=0:
   sky(c,'09222e','36706b','edb55e')
   place.haze(c,796,403,653,'cbe192',.79)
   for j in range(23):
    x=j*97-191
    stroke(c,'c8e8a5',(x,-42),(x-463,701),44,0,.29)
  if q<.44:
   w=S(t,55.59,56.23)
   u=S(q,-.02,.44)
   for i in range(19):
    x=i*104-66-w*91
    flame(c,x,1175-1510*u*(1+.11*sin(i*31)),8.1*w*w*(1+.14*sin(i))*(1-u)+.01,t+i)
   if t<55.9:return
  words=('知之为知之','人法地地法天','兼相爱交相利','温故而知新','天行有常','不战而屈人之兵','天地与我并生','仁义礼智信','上善若水','君子和而不同','道法自然','民为贵社稷次之','知人者智','礼之用和为贵','学而时习之','己所不欲','大道之行也','得道者多助','慎终如始','名可名非常名','不积跬步')
  for i in range(21):
   x=793+(i-10)*(80+28*S(q,1.68,2.95))
   y=276+870*(1-S(q,-.29+.017*abs(i-9),.21+.016*abs(i-9)))+37*sin(i*6.6+q*1.4)
   with at(c,x,y,1,.018*(i-10)):
    box(c,'c78e4b',-34,-142,68,701);box(c,'eec778',-32,-141,52,699)
    stroke(c,W,(-26,-133),(-26,591),3)
    for k,ch in enumerate(words[i]):
     letters(c,ch,-4,-72+k*81,45,B,1,op=.89)
    for k in (-119,483):box(c,B,-41,k,82,7)
  if q<-.2:return
  lift=S(q,-.2,.145)
  haze=grad(0,545,0,898,'795232',D)
  box(c,haze,0,664+235*(1-lift),1600,270)
  for i in range(8):cast.witnesses(c,t,190+i*201,720+654*(1-lift),.77+.27*cos(i),1 if i<4 else -1,i,True)
  h=S(q,.86,1.86)
  portrait(c,t,216-350*(1-h),510-109*h,1.82,.25-.31*h,1,False,True)
  portrait(c,t,1397+352*(1-h),513-49*h,1.73,.17-.14*h,-1)
  flecks(c,t,51);return
 q=t-59.12
 track.grove(c,t,q)
 if q<3.62:
  inscription(c,'周','函谷','',1394,154,S(q,0,.21)*(1-S(q,2.55,3.38)))
  birds(c,t,957-67*q,136,1.5,12)
 if q>2.81:
  v=S(q,2.81,4.46);k=S(q,4.42,6.17)
  for j,name in enumerate('儒道墨法名农'):
   x=190+j*240;y=1031-700*v+84*cos(j*22)+105*k
   with at(c,x,y,1,(j-2.5)*(.01+.081*k)):
    box(c,B,-77,-212,154,888);box(c,'b3763d',-71,-210,142,884)
    box(c,'e4b667',-67,-206,121,879)
    letters(c,name,-1,-88,109,'231e21',0)
    for p in range(11):stroke(c,'62432c',(-41,22+21*p),(37,22+21*p),3)
  for i,col in enumerate(('d6a965','aa6536','5e3d2b',B)):
   yy=937-687*k+i*114
   pts=[(x,yy+47*sin(x*.009+i*6+t)+62*sin(x*.004+i+t*.7)) for x in range(-20,1641,20)]
   poly(c,col,pts+[(1660,950),(-66,950)])
   line(c,Y,2.3,pts)
  flecks(c,t,145)
# A chain of gifts. Patina and gold travel from the bronze to the coins to the jade.
def disc(c,z,r,col,w):
 with at(c,0,0,z):
  for i in range(5):arc(c,0,0,r-i*w*.22,w*.24,col[i])
  for j in range(36):
   with at(c,0,0,1,j*TAU/36):
    x=r-w*.44
    line(c,Y,2.9,[(x-11,10),(x-11,-10),(x+11,-10),(x+11,4),(x-3,4),(x-3,-2)])
def gifts(c,t):
 if t<66.93:
  q=S(t,65.29,66.94);place.kiln(c,t,q);embers(c,t,87)
  l=S(q,0,.63)
  portrait(c,t,236+94*l,415-75*l,2.88-1.02*l,.37-.52*q,1,False,True)
  with at(c,744+283*l,496-56*l,2.91-1.58*l,.97-.93*l):
   poly(c,D,[(-47,487),(-47,-214),(0,-323),(47,-214),(47,487)])
   poly(c,'315f56',[(-42,476),(-42,-212),(0,-318),(42,-212),(42,476)])
   stroke(c,W,(0,-315),(4,459),11)
   for k in (-1,1):
    line(c,Y,4,[(k*44,439),(k*44,-211),(0,-321)])
    for j in range(20):
     y=j*33-189
     poly(c,'153734',[(24*k,y-14),(37*k,y),(24*k,y+14),(10*k,y)])
   glint(c,6,357-591*q,35+116*bell(q-.38,.23))
  inscription(c,'越','会稽','',1396,131)
 elif t<68.52:
  q=lin(t,66.93,68.52);place.threshold(c,t,True)
  hall(c,912-100*q,590,.89+.22*q)
  for j in (-1,1):cast.witnesses(c,t,789+256*j,709,1.14-.14*j,-j,3 if j<0 else 1,j>0)
  with at(c,986-185*S(q,0,.46),716,1.74-.74*S(q,0,.46),-1.26*(1-S(q,0,.46))):
   box(c,D,-53,-634,106,634);box(c,'b5753f',-44,-628,82,622)
   for i in range(11):
    stroke(c,'704128',(-42+7*i,-619),(-36+7*i,0),3.6)
   stroke(c,Y,(-39,-622),(-39,-6),5)
   for j in (-505,-465,-119,-94):box(c,D,-52,j,104,15)
  for j in range(13):
   a=lin(q,.37+j*.015,1.02+j*.02);x=811+741*sin(4*j)*a;y=549-416*sin(pi*a)+379*a
   if a: 
    with at(c,x,y,1,j+a*3):
     oval(c,'9f5e27',0,0,22+48*a);arc(c,0,0,21+48*a,6,'ffe58b');box(c,B,-11,-11,22,22)
  inscription(c,'秦','南门','',187,141)
 elif t<70:
  q=lin(t,68.52,70);place.threshold(c,t,False)
  for k in (-1,1):
   hall(c,784+561*k,571,.71)
   cast.witnesses(c,t,800+571*k,667,1.07+.22*k,-k,4 if k<0 else 2)
  v=S(q,.72,1)
  with at(c,800,416-92*S(q,0,.63)+125*v,.68+.52*S(q,0,.92)+7.9*v,q*.57):
   disc(c,1,244,['fbd797','294c46','42786a','386559','224143'],153)
   import filigree
   filigree.jade(c,244,q)
   glint(c,-198,-109,52+123*bell(q-.36,.12))
  for k in (-1,1):
   with at(c,800+(137+631*v)*k,631-42*q+322*v,-k,0,1):
    poly(c,B,[(-127,58),(-67,39),(4,23),(92,-6),(59,78),(-72,152),(-460,413),(-569,193)])
    poly(c,F,[(-213,51),(-117,-5),(-29,5),(97,-21),(103,-14),(41,19),(-89,72),(-159,97)])
    for i in range(3):stroke(c,'b26b35',(-23,14+i*11),(61,0+i*11),3.8)
  inscription(c,'赵','完璧','',191,141)
 else:
  q=lin(t,70,71.59);place.islet(c,t,q)
  skiff(c,t,1318-262*q,595,408-95*q)
  for j in range(9):
   x=260+325*j-1413*q;y=171+128*sin(7*j+q*6)-199*bell(x-682,226)
   with at(c,x,y,.42+(j%3)*.25,.29*sin(j+t*4)):
    poly(c,'fadc9c',[(-84,-100),(4,-62,39,-127,82,-111),(59,148),(-20,105,-30,161,-93,113)])
    letters(c,'离骚',4,11,72,'4b3627',0,vertical=True)
  with at(c,693+251*(1-S(q,0,.64)),354+53*(1-S(q,0,.66)),1+1.55*(1-S(q,-.08,.68))):
   c.translate(-693,-354);cast.poet(c,t,q)
  rushes(c,t,-q*720,866,1.22);inscription(c,'楚','汨罗','',151,282)
# The unoccupied place above the stair. Bead-fringe becomes falling lamps.
def stair(c,z,base=476):
 box(c,D,0,base,1600,1001-base)
 for j in range(21):
  a=(j/20)**1.81;w=156+602*a
  y=base+(1036-base)*a
  box(c,'332623',800-w,y,w*2,27)
  box(c,'ad7138',800-w,y,w*2,1.4+2*a)
 for k in (-1,1):
  for j in range(12):
   a=(j/11)**1.97;x=800+(181+516*a)*k;y=base+454*a
   stroke(c,'924224',(x,y),(x,y-53-82*a),10+22*a,1)
   oval(c,Y,x,y-65-82*a,11+17*a)
   box(c,D,x-8-19*a,y-62-82*a,16+38*a,10+12*a)
  line(c,Y,6,[(800+183*k,base-47),(800+709*k,base+329)])
def beads(c,t,h,m=0):
 for k in range(-10,11):
  x=800+68*k
  l=248+169*abs(k/10)**2.4
  y=h+8*cos(k+t)
  if y+l<0:continue
  dx=12*sin(t*5+k*.6)+m*(k*29)
  stroke(c,Y,(x,y),(x+dx,y+l),1.7,1,.9)
  for j in range(13):
   f=(j+1)/13
   oval(c,D,x+dx*f,y+l*f,9)
   oval(c,R if j%4==0 else Y,x+dx*f,y+l*f,6,8)
   oval(c,W,x+dx*f-2,y+l*f-3,2.1)
   if j==12:stroke(c,P,(x+dx,y+l),(x+dx+11*sin(t*7+k),y+l+67),9,0)
def seals(c,t,q,k,x,y,s,a,word,holder=''):
 with at(c,x,y,s,a):
  if holder:
   # A narrow jade handle leaves the whole cinnabar face for the title.
   retired=holder=='臧荼' and S(t,98.04,98.31)
   gold=blend('fff0b4','f3dbad',retired)
   for col,w in ((D,20),('40776a',15),('b7d5ac',3)):
    line(c,col,w,[(-29,-68),(-36,-97,-8,-113,15,-99),(37,-85,23,-74,8,-87),(-5,-100,-17,-84,-8,-73)])
   box(c,'315c50',-39,-81,78,10)
   box(c,F,-35,-80,70,2)
   box(c,'1d3835',-68,-69,136,144)
   poly(c,'90bda0',[(-66,-66),(-58,-76),(58,-76),(66,-66)])
   poly(c,'4f8978',[(k*62,-64),(k*68,-68),(k*68,65),(k*61,72)])
   box(c,grad(0,-66,0,69,'f8f3c1','a5c296'),-63,-67,126,136)
   box(c,grad(0,-63,0,63,blend('c23820','625640',retired),blend('761913','273d39',retired)),-59,-63,118,127)
   line(c,'ffcc83',1.9,[(-55,-59),(55,-59),(55,59),(-55,59),(-55,-59)])
   for j in (-1,1):
    stroke(c,'f9b966',(j*51,9),(j*6,9),2,1)
   poly(c,F,[(-4,9),(0,5),(4,9),(0,13)])
   # Keep the same cap height on long titles, with slightly narrower strokes.
   with at(c,0,-24,.68 if len(word)==3 else .92,0,1):
    for dx in (-.66,.66):
     letters(c,word,dx,0,56 if len(word)==3 else 61,gold,1,space=.91)
   for dx in (-.34,.34):
    letters(c,holder,dx,34,41,'fff1be',1,space=1.06)
   return
  # A jade seal instance with an ornamental coiled base.
  poly(c,'eff0bc',[(-109,-93),(85,-124),(115,-92),(115,62),(89,91),(-109,91)])
  poly(c,'548575',[(85,-124),(115,-92),(115,62),(89,91)])
  poly(c,'83a88d',[(-109,-93),(85,-124),(115,-92),(89,-62)])
  box(c,'97221c',-100,-83,181,164)
  line(c,F,3,[(-92,-75),(72,-75),(72,72),(-92,72),(-92,-75)])
  letters(c,word,-10,-1,124,F,2,edge=1.1)
  for j in range(4):
   a=j*TAU/4
   with at(c,-10,-136,.93,a*.05):
    line(c,'1b4642',11,[(-54+j,-3),(-101,-114,-5,-123,24,-50),(85,-96,122,-47,67,3)])
    line(c,F,2,[(-58+j,-4),(-101,-114,-5,-123,24,-50),(85,-96,122,-47,67,3)])
def court(c,t):
 q=t-74.60
 if t<80.52:
  a=S(q,0,2.32);v=S(q,3.03,3.37)
  sky(c,'1b1924','c8381d','d78032')
  place.winds(c,t,177,'faa052',-39)
  embers(c,t,102)
  track.climb(c,t,q,flame)
  hit=bell(q-1.56,.16)
  seals(c,t,q,1,811+33*(1-a),223+159*S(q,.15,1.56)-46*v,.29+1.03*S(q,.24,1.58)+.29*hit+v*.32,-.21*(1-a),'秦')
  beads(c,t,-497+354*S(q,.33,2.98)-585*S(q,3.23,4.28),S(q,3.2,4.21))
  if q<3.04:inscription(c,'秦','咸阳','',1394,190,S(q,0,.25)*(1-S(q,1.1,2.16)))
  if q>3.06:
   v=S(q,3.1,4.42)
   # The seal and the red doorway separate around a jagged fissure.
   for k in (-1,1):
    x=800+k*(511+316*(1-v))
    box(c,'55231c',x-289,-45,578,1030)
    for j in range(7):box(c,'842b20',x-281+j*82,-50,66,1020)
    for j in range(35):oval(c,Y,x-248+j%7*82,151+j//7*142,9)
    stroke(c,Y,(x-k*281,-50),(x-k*281,982),6,1)
   d=S(q,4.17,5.25)
   pts=[(802+38*sin(j*32)+16*cos(j*4),-28+j*41) for j in range(26)]
   path1=pts[:max(1,int(26*S(q,3.49,4.61)))]
   if len(path1)>1:
    line(c,Y,13,path1)
    line(c,W,4,path1)
   if d:
    for k in (-1,1):
     offset=[(x+k*975*d*(.91+.31*sin(j*19)**2),y) for j,(x,y) in enumerate(pts)]
     poly(c,D,pts+offset[::-1]);line(c,Y,4,offset)
    embers(c,t);glow(c,800,476,d*249+1,'d45518',.84)
    flame(c,800,583,1.42*d+.01,t)
 else:
  q=t-80.52
  night.workers(c,t,q)
  for j in range(46):
   u=(.32*t+j*.67)%1;x=(j*71+48*q)%1800-102;y=635-783*u
   s=.32+.96*sin(j*7)**2
   with at(c,x,y,s):
    glow(c,0,0,88,'ff8c31',.33)
    box(c,P,-13,-24,26,41);box(c,F,-10,-20,19,31)
    stroke(c,P,(-9,14),(11,14),2)
  ridge(c,12,713)
  for i in range(12):
   xx=i*168-255+84*q
   walker(c,xx,724,1.21+.25*sin(i),t*.86+i*.181,i)
   if i%2:
    stroke(c,D,(xx+19,639),(xx-18,470),7)
    flame(c,xx-18,474,.46,t+i)
  for j in range(4):
   x=j*771+1167-q*935
   if -211<x<1844:
    with at(c,x,964,2.32,.08*sin(j)):
     box(c,D,-46,-588,92,706);box(c,'834222',-34,-588,17,708)
     for y in (-133,-326):
      for i in range(5):stroke(c,Y,(-48,y+i*7),(45,y+i*7+9),3,1)
  embers(c,t)
def uprising(c,t):
 q=t-83.74
 if q<3.23:
  night.firetown(c,t,q,flame)
  for i in range(20):
   x=37+i*93-51*q
   walker(c,x,699,1,t*.61+i*.12,i)
  for i in range(6):
   x=50+i*323-115*q
   y=667-211*S(q,.23+i*.084,1.21+i*.084)
   walker(c,x,751,1.51,t*.57+i*.51,i+3)
   line(c,D,10,[(x+23,567),(x+83,y-145)])
   flame(c,x+83,y-141,.86,t+i*2)
  a=S(q,.41,1.62)
  portrait(c,t,235-731*(1-a),462-83*a,2.17,.29-.48*a)
  if q>1:
   with at(c,575,711+622*(1-a),1,.19):
    poly(c,'6e3522',[(-25,470),(-21,-277),(19,-277),(22,451)])
    for j in range(5):box(c,Y,-26,-276+j*12,48,4)
    flame(c,0,-268,1.74,t)
  embers(c,t,147)
 elif q<6.32:
  a=lin(q,3.23,6.32)
  pursuit.chase(c,t,a)
 else:
  q=t-90.06
  if q<1.55:pursuit.across(c,t,q)
  else:pursuit.fall(c,t,q,ford)
def ford(c,t):
 q=t-93.18;a=lin(q,0,3.14)
 approach=S(q,-.50,0)
 entry=1-S(q,-.03,.76)
 sky(c,'102834','b0624d','ffe68a')
 if q<-.001:
  from empires_jiang import frame
  x,y,*_=frame(t)
  sun(c,x,y,15+222*S(t,92.70,93.07),False)
 else:sun(c,916-76*entry,311,237,False)
 clouds(c,t,165*q,244,.84,W,.42)
 peaks(c,533,131*a-208*entry,265,('192e37','515153','c5865b'),28)
 water(c,t,921,317+111*S(t,92.744,92.918),958,True)
 skiff(c,t,973-88*a+382*entry-421*(1-approach),544+145*entry-208*(1-approach),41+(176+531*entry)*approach**2)
 birds(c,t,1117+281*a,159,1.09,6)
 with at(c,594-486*entry-481*(1-approach),681+69*entry,1+.17*entry-.19*bell(q-.83,.38)):
  c.translate(-594,-681)
  poly(c,D,[(-340,691),(146,679),(319,642),(624,661),(798,711),(670,733),(800,889),(960,1077),(-336,1077)])
  gallop(c,t,312-92*a,669,1.18,False,True,True)
  duet.ashore(c,t,620-80*a,680,a)
 if a>.32:
  for i in range(101):
   u=((q-1.01)*.72-i*.0075)
   if u<0 or u>1.29:continue
   x=586+872*u+41*sin(i*3)
   y=652+92*sin(u*3.5)+60*sin(i*11)*u
   stroke(c,'a11414',(x,y),(x+114*u,y),2+i%8,0,.87)
  v=S(a,.43,.89)
  with at(c,1811-519*v,366,-2.36,-.05,2.36):
   c.push_group()
   witness(c,t,6,.12+.24*v)
   c.pop_group_to_source();c.paint_with_alpha(.67*v)
 rushes(c,t,-209*a+1831*entry+771*(1-approach)+313*(1-S(t,92.9,93.09)),953+470*(1-S(t,92.858,93.11)),1.63+3.72*entry)
 if t>=93.18:inscription(c,'楚','乌江','',147,153,S(t,93.18,93.42))
def doors(c,t):
 q=t-96.32
 l=1-S(q,.04,1.49)
 with at(c,800,366,1+.73*l):
  c.translate(-800,-366);night.lacquer(c,t,S(q,.1,2.8))
 with at(c,800,366,1+1.18*l):
  c.translate(-800,-366);duet.throne(c,t,q)
 for k in (-1,1):
  if k==1:
   stamp(c,'汉',927+257*l,235,49,1-S(q,2.52,3.13))
  for i in range(4):
   u=i/4
   a=S(q,1.21+i*.19,1.69+i*.19)
   x=800+k*(267+517*u)*(1+l*(2+u))
   y=569+227*u+297*l
   duet.vassal(c,x,y,(.88+.73*u)*(1+1.74*l),k,i,a)
 if t<99.31:inscription(c,'汉','关中','',180,156)
 # Stagger the grants. The earlier Yan seal turns jade as the later one lights up.
 ranks=((('楚王','韩信',97.18),('梁王','彭越',97.35),('淮南王','英布',97.52),('长沙王','吴芮',97.77)),
        (('韩王','信',97.26),('赵王','张耳',97.43),('燕王','臧荼',97.61),('燕王','卢绾',98.09)))
 for k,bank in zip((-1,1),ranks):
  for i,(title,holder,start) in enumerate(bank):
   x=800+k*(241+144*i)
   y=325+24*i
   # Recede into the individual ranks just ahead of the closing door leaves.
   gap=824-815*S(q,2.99,5.46)-abs(x-800)
   show=S(t,start,start+.18)*S(gap,12,96)
   if not show:continue
   hit=bell(t-start-.16,.09)
   glow(c,x,y,127,'ffad38',.75*hit)
   seals(c,t,q,k,x,y-37*(1-show),show*(1+.03*hit),k*.12*(1-show),title,holder)
 if t>=99.31:
  a=S(q,2.99,5.46);b=S(q,4.29,6.04)
  for k in (-1,1):
   with at(c,800+k*(824-815*a),0,k,0,1):
    box(c,'6d211b',0,-80,892,1060)
    for j in range(9):
     x=91*j
     box(c,'972b1d',x+10,-46,79,999)
     box(c,'411d1a',x+17,-46,7,999)
     for i in range(7):
      y=51+126*i
      oval(c,D,x+54,y,17)
      oval(c,'cd883a',x+51,y-5,15)
      oval(c,'ffdb8f',x+46,y-10,4)
    for i in range(5):box(c,'341f1a',0,145+i*160,922,18)
    box(c,'c58938',0,-50,8,1000)
    oval(c,'271f19',202,437,101);arc(c,201,437,88,5,Y)
    for i in range(18):
     with at(c,202,437,1,TAU*i/18):poly(c,Y,[(62,-8),(88,0),(62,9),(47,1)])
    oval(c,'995623',200,439,45);arc(c,198,439,34,4,F)
    arc(c,204,505+14*sin(6*t),61,13,'e09b3e')
  if b>0:
   box(c,D,0,-2,1600,903,.42*b)
   beads(c,t,-443+254*b)
   for j in range(4):
    w=S(q,4.55+j*.29,5.32+j*.29)
    if w>0:
     with at(c,819+117*j,455,1,.39*(-1)**j):
      stroke(c,'ffeabc',(-1475,-380+j*101),(-1475+w*3440,-380+j*101),27*(1-w)+4,.12,.8)
      glint(c,-1475+w*3440,-380+j*101,68*(1-w)+3)
  if q>6.39:
   a=S(q,6.39,7.71)
   for j in range(18):
    x=j*107-51
    y=1017-(1380+131*sin(j*11))*a
    box(c,'d5a24b',x,y,96,1610);box(c,'f4d384',x+3,y+4,81,1594)
    stroke(c,'582c15',(x-12,y+244),(x+104,y+244),16,1)
def records(c,t):
 if 105.53<=t<108.64:
  frontier(c,t);return
 q=t-103.85
 if q<1.68:
  sky(c,'151e2a','954329','efa451')
  # The scrolls open in the same order as the books on the earlier stage.
  chart.lattice(c,t,S(q,0,.78))
  for j in range(14):
   x=421+99*j-q*98;y=135+92*cos(j*18+q)
   box(c,'64321f',x-42,y,88,749)
   box(c,'d3aa65',x-37,y,68,743)
   letters(c,('仁义礼智信','诗书礼易春秋','温良恭俭让')[j%3],x-3,y+270,64,B,0,vertical=True,space=1.39)
  v=S(q,0,1.28)
  portrait(c,t,164+216*v,398-36*v,2.84-.98*v,.23-.34*v,beard=True)
  v=S(q,.96,1.7)
  if v>0:
   for j in range(9):
    with at(c,1929+263*sin(8*j)-2691*v,188+j*111-242*v,1.52+.58*sin(j),.68*sin(t*3+j)):
     poly(c,'e9cf8a',[(-138,-82),(82,-133),(116,68),(-95,138)])
     for i in range(6):stroke(c,'865b3f',(-107,-62+i*27),(46,-98+i*27),3,1)
 else:
  q=t-108.64;v=S(q,0,1.4)
  sky(c,'e7c889','d49550','995d2c')
  for j in range(26):
   x=(j*73-151*q)%1896-154
   box(c,'a46032',x-31,-4,61,912)
   box(c,'e6b767',x-26,-4,55,912)
   for k in range(9):
    stroke(c,'875127',(x-18,151*k-58+j*5),(x+13,151*k+41+j*5),2,0,.52)
  for y in (129,658):box(c,'57311e',0,y,1600,19)
  letters(c,'史',649,418,512,D,0,op=.19+.81*v)
  pts=[(432,386),(521,380),(795,312),(923,327)]
  bristle(c,S(q,0,.69),pts,51,D)
  x=402+546*S(q,0,.81)
  y=388-68*S(q,0,.76)
  with at(c,x,y,1,.66):
   box(c,K,-19,-897,38,781);box(c,Y,-9,-897,3,775)
   poly(c,D,[(0,7),(-39,-33,-44,-113,-23,-136),(19,-136),(55,-51,10,-29,0,7)])
   for j in range(4):box(c,'9c421e',-22,-171+j*9,46,5)
  portrait(c,t,1876-623*v,383,1.61+.66*v,.15+.19*v,-1,False,True)
def puppet(c,t):
 q=t-110.22;v=S(q,1.34,4.86)
 chart.theatre(c,t,v)
 for k in (-1,1):
  for j in range(4):
   x=800+k*(244+j*114+108*v+(1-S(q,0,1.44))*432)+113*sin(q*1.53)
   y=601+j*73+166*(1-S(q,0,1.44))
   box(c,'241920',x-101,y,202,136)
   stroke(c,Y,(x-101,y),(x+101,y),3,1)
   cast.audience(c,t,x,y,(.98+.31*j)*(1+1.49*(1-S(q,0,1.44))),k,j)
 # An articulated shadow on a lacquer screen. Five strings meet a moving crossbar.
 with at(c,792+40*sin(q*1.6),582-118*v-31*sin(q*4),1+1.19*v+1.26*(1-S(q,0,1.39)),-.14*sin(4*q)):
  poly(c,'381e1e',[(-51,-146),(38,-149),(72,14),(-95,14)])
  poly(c,D,[(-68,0),(-82,39),(71,39),(58,0)])
  box(c,Y,-65,21,125,5)
  poly(c,'8e281e',[(-35,-140),(36,-147),(46,-6),(-62,-2)])
  poly(c,D,[(-46,-137),(-11,-89),(45,-139),(1,-62)])
  oval(c,D,0,-177,29,35);box(c,B,-41,-209,82,17)
  stroke(c,F,(-56,-210),(51,-210),5,1)
  line(c,F,2,[(-17,-177),(-2,-171),(18,-180)])
  for k in (-1,1):
   x=114*k;y=-149+51*cos(5*t+2*k);p=(x+k*37,y-49-52*sin(3*t))
   for col,w in [(D,35),('b53523',20)]:
    line(c,col,w,[(31*k,-138),(x,y),p])
    line(c,col,w,[(k*33,7),(k*43,27),(k*(56+23*cos(4*t)),76+16*sin(3*t+k))])
   oval(c,Y,k*33,17,6)
   for a in [p,(x,y),(k*29,-205)]:
    stroke(c,'46252a',a,(a[0]+56*sin(t*2),-1005),3.4,1)
    stroke(c,F,a,(a[0]+56*sin(t*2),-1005),1.4,1)
    oval(c,Y,*a,6)
   oval(c,D,x,y,9);oval(c,F,x,y,4)
  stroke(c,Y,(-54,-68),(50,-68),9,1)
 if q>1.27:
  p=S(q,1.27,2.93)
  for k in (-1,1):
   with at(c,795+k*(1001-413*p+67*cos(q*2)),319,1.77*k,-k*.14,1.77):
    poly(c,D,[(-162,-315),(335,-310),(198,455),(143,242),(96,152),(42,177),(19,142),(14,50),(-31,7),(3,-58),(7,-127),(-236,-218)])
    line(c,Y,3,[(8,-121),(3,-57),(-31,7),(14,50),(19,142),(42,177)])
    poly(c,R,[(4,-72),(106,-117),(52,-63)])
    oval(c,Y,39,-84,5)
    poly(c,'561f1c',[(13,72),(129,50),(27,103)])
    line(c,'deac60',2,[(15,88),(42,88),(118,64)])
 embers(c,t,67)
def cup(c,x,y,z):
 with at(c,x,y,z):
  poly(c,'224547',[(-182,-4),(-129,41),(-97,92),(98,92),(129,41),(182,-4)])
  for k in (-1,1):
   line(c,Y,7,[(k*166,-13),(k*285,-41,k*221,69,k*125,33)])
   line(c,Y,4,[(k*181,-3),(k*126,43),(k*96,92),(0,92)])
  for i in range(13):
   with at(c,(i-6)*16,58,.77):
    line(c,Y,2,[(-11,19),(-11,-9),(8,-9),(8,9),(0,9),(0,-4)])
  oval(c,F,0,0,186,46);oval(c,'65291c',0,-1,179,39)
  line(c,W,2,[(-139,-11),(-107,-49,128,-16,156,0)])
def divided(c,t):
 q=t-116.38;v=S(q,3.73,5.08)
 enter=1-S(q,.01,1.51)
 with at(c,800+154*enter,450,1+.56*enter,-.14*enter):
  c.translate(-800,-450);chart.heaven(c,t,q)
 # The three shafts of light resolve into the central axis of the palace.
 for j,(x,y,col,word) in enumerate([(341,352,'1f4348','蜀'),(800,239,'712a21','魏'),(1263,363,'3d4941','吴')]):
  a=S(q,j*.34,j*.34+.49)
  if a:
   x=L(x,800,v)+364*enter+109*sin(q*1.82)*(1-v)
   y=L(y,313,v)+138*enter
   glow(c,x,y,296,'fbe2a0',.23*a)
   for m in range(8):
    b=pi*.25*m+t*.23
    stroke(c,Y,(x+93*cos(b),y-66+93*sin(b)),(x+148*cos(b),y-66+148*sin(b)),4,0,a*(1-v))
   poly(c,col,[(x-130,y+211),(x+130,y+211),(x+274,729),(x-265,729)],.94)
   for n in range(12):
    w=111+n*8;u=y+259+n*9
    stroke(c,Y,(x-w,u),(x+w,u),1.6,1,.72)
   glow(c,x,y-66,105,D,.33)
   hall(c,x,y+254,.66*a*(1+.61*enter))
   if v<.98:
    letters(c,word,x,y-66,116,F,0,op=a*(1-v),edge=7)
   cast.triad(c,x,y+349,j,t)
 ridge(c,0,688)
 k=S(q,1.13,1.88)*(1-S(q,4.07,4.71))
 if k>.01:
  z=(.54+.69*k)*(1+.92*bell(q-2.23,.56));y=952-354*k
  mid=800+353*sin((q-2.14)*1.69)
  cup(c,mid,y,z)
  for j in range(3):
   a=.49*j+t*.59
   x=mid+105*z*cos(a*2.55)
   oval(c,Y,x,y+10*sin(a*3),16,8)
   for i in range(4):
    points=[]
    for h in range(16):
     u=h/15
     points.append((x+15*sin(u*9+j+t*5)+u*47*cos(u*4+t+i),y-u*158))
    line(c,F,2+2*i,points,.21*k)
 if q>4.19:
  h=S(q,4.19,5.27);run=S(q,5.16,6.09)
  if q>4.78:
   zoom=.62+.53*run
   back=S(q,4.78,5.2)
   with at(c,800,572-109*run+681*(1-back),zoom):
    c.translate(-800,-518)
    terrace(c)
  for j in range(46):
   phase=(j*91.317)%TAU;speed=(1.18+.44*sin(j))
   r=33+(1-h)*301+1041*run*speed
   x=800+r*cos(phase);y=499+r*sin(phase)
   stroke(c,Y,(x,y),(x+.46*r*cos(phase),y+.46*r*sin(phase)),3.6,0,.83)
  cast.successor(c,801-1426*run,878+566*run,.1+2.16*h+3.28*run,t)
  embers(c,t,88)
def draw(c,t):
 if t<65.29:fn=schools
 elif t<71.59:fn=gifts
 elif t<74.60:fn=battlements
 elif t<83.74:fn=court
 elif t<93.18:fn=uprising
 elif t<96.32:fn=ford
 elif t<103.85:fn=doors
 elif t<110.22:fn=records
 elif t<116.38:fn=puppet
 else:fn=divided
 with at(c):fn(c,t)
