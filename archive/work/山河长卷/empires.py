"""烽烟、竹简、车辙、江流、丝路和一盏酒。每场由绝对时间独立寻址。"""
from ink import *
from mountains import *
from palace import hall,walker
from writing import letters,stamp,inscription
from empires_faces import witness
import empires_roles as cast
import empires_duel as duet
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
 a=t-52.93
 if t<56.2:
  v=S(a,.14,2.9);place.torn(c,t,v)
  for j in range(21):
   x=28+j*96-240*v
   banner(c,x,652, .41+.26*cos(j*4.7),t,B if j%2 else '902318')
   if j%3==1:flame(c,x+36,622,.6+.36*cos(j),t+j)
  for j in range(5):
   x=179+j*379-433*v
   cast.witnesses(c,t,x,736,.82+.55*abs(sin(32*j)),1 if j%3 else -1,j)
  for i,s in enumerate('齐楚燕韩赵魏秦'):
   vj=S(a,.06+.155*i,.38+.155*i)
   if vj>.01:
    x=246+i*219-49*v
    with at(c,x,1040-vj*311,.79,0,1):
     banner(c,0,0,1.18+.24*sin(i*9)**2,t,(P,'165252','9e2b1e','17282c')[i%4],s)
  embers(c,t,131);inscription(c,'东周','春秋','',1394,144,S(a,0,.24)*(1-S(a,1.9,2.66)))
  if t>55.66:
   with at(c,2184-2454*S(t,55.66,56.27),538,1,-.25):
    streamer(c,0,-347,2150,700,t,'912419',1,123)
  return
 if t<59.12:
  q=t-56.2
  sky(c,'09222e','36706b','edb55e')
  place.haze(c,796,403,653,'cbe192',.79)
  for j in range(23):
   x=j*97-191
   stroke(c,'c8e8a5',(x,-42),(x-463,701),44,0,.29)
  words=('知之为知之','人法地地法天','兼相爱交相利','温故而知新','天行有常','不战而屈人之兵','天地与我并生','仁义礼智信','上善若水','君子和而不同','道法自然','民为贵社稷次之','知人者智','礼之用和为贵','学而时习之','己所不欲','大道之行也','得道者多助','慎终如始','名可名非常名','不积跬步')
  for i in range(21):
   x=793+(i-10)*(80+28*S(q,1.68,2.95))
   y=276+870*(1-S(q,.03*abs(i-9),.36+.031*abs(i-9)))+37*sin(i*6.6+q*1.4)
   with at(c,x,y,1,.018*(i-10)):
    box(c,'c78e4b',-34,-142,68,701);box(c,'eec778',-32,-141,52,699)
    stroke(c,W,(-26,-133),(-26,591),3)
    for k,ch in enumerate(words[i]):
     letters(c,ch,-4,-72+k*81,45,B,1,op=.89)
    for k in (-119,483):box(c,B,-41,k,82,7)
  haze=grad(0,545,0,898,'795232',D)
  box(c,haze,0,664,1600,270)
  for i in range(8):cast.witnesses(c,t,190+i*201,720,.77+.27*cos(i),1 if i<4 else -1,i,True)
  h=S(q,.86,1.86)
  portrait(c,t,216-350*(1-h),510-109*h,1.82,.25-.31*h,1,False,True)
  portrait(c,t,1397+352*(1-h),513-49*h,1.73,.17-.14*h,-1)
  flecks(c,t,51);return
 q=t-59.12
 place.inkcourt(c,t,q)
 h=S(q,1.3,2.62)
 clouds(c,t,q*114,296,.79,'b199ae',.32)
 for j in range(8):walker(c,25+j*215+37*q,712,.63,t*.73+j*.39,j)
 for k in (-1,1):
  x=801+k*(235+196*(1-h))
  with at(c,x,703,2.05 if k==-1 else 2.12):
   cast.salutation(c,t,k==-1)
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
  portrait(c,t,373-95*q,337,1.86,.37-.52*q,1,False,True)
  with at(c,931+126*q,445,1.33,.73-.69*q):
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
  hall(c,820,590,1.06)
  for j in (-1,1):cast.witnesses(c,t,789+256*j,709,1.14-.14*j,-j,3 if j<0 else 1,j>0)
  with at(c,801,716,1,-1.26*(1-S(q,0,.46))):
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
  with at(c,800,416-92*S(q,0,.63),.68+.52*S(q,0,.92),q*.57):
   disc(c,1,244,['fbd797','294c46','42786a','386559','224143'],153)
   glint(c,-198,-109,52+123*bell(q-.36,.12))
  for k in (-1,1):
   with at(c,800+137*k,631-42*q,-k,0,1):
    poly(c,B,[(-127,58),(-67,39),(4,23),(92,-6),(59,78),(-72,152),(-460,413),(-569,193)])
    poly(c,F,[(-213,51),(-117,-5),(-29,5),(97,-21),(103,-14),(41,19),(-89,72),(-159,97)])
    for i in range(3):stroke(c,'b26b35',(-23,14+i*11),(61,0+i*11),3.8)
  inscription(c,'赵','完璧','',191,141)
 else:
  q=lin(t,70,71.59);place.islet(c,t,q)
  skiff(c,t,1053+185*q,595,416)
  for j in range(9):
   x=260+325*j-1413*q;y=171+128*sin(7*j+q*6)-199*bell(x-682,226)
   with at(c,x,y,.42+(j%3)*.25,.29*sin(j+t*4)):
    poly(c,'fadc9c',[(-84,-100),(4,-62,39,-127,82,-111),(59,148),(-20,105,-30,161,-93,113)])
    letters(c,'离骚',4,11,72,'4b3627',0,vertical=True)
  cast.poet(c,t,q)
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
def seals(c,t,q,k,x,y,s,a,word):
 with at(c,x,y,s,a):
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
  for i in range(7):
   x=800+204*(i-3)*(1+.7*a)
   with at(c,x,0,1,.036*sin(t*2+i)):
    poly(c,'191f23', [(-81,-22),(81,-22),(81,253),(0,174),(-81,253)])
    for k in (-1,1):line(c,Y,3,[(72*k,0),(72*k,237),(0,169)])
    for k in range(3):line(c,'ae783d',4,[(-57,42*k),(0,51+k*42),(57,42*k)])
  embers(c,t,102)
  for k in (-1,1):
   hall(c,800+k*(550+161*a),544,.92+.34*a)
   banner(c,800+k*(223+219*a),533,.88,t,P,'秦' if k==1 else '')
  stair(c,a)
  for k in (-1,1):
   for j in range(5):
    u=(j/5)**1.56
    cast.witnesses(c,t,800+k*(258+561*u),538+272*u,.57+.97*u,-k,1+3*(j%2),True)
  seals(c,t,q,1,811,408-68*a-46*v,.69+.75*a+v*.32,0,'秦')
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
  embers(c,t)
def uprising(c,t):
 q=t-83.74
 if q<3.23:
  night.firetown(c,t,q,flame)
  for i in range(20):
   x=37+i*93-51*q
   banner(c,x,623,(.86+.28*sin(i))*S(q,(i%4)*.13,.65+(i%4)*.13)+.01,t,P)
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
  night.storm(c,t,a)
  for i in range(9):gallop(c,t+.283*i,296*i-471+322*a,611+13*cos(i),.53,True,True)
  for j in range(12):
   banner(c,(375*j-1021*a)%1960-128,638,.64+.24*sin(j),t,P)
  ridge(c,-971*a,724)
  gallop(c,t,211+855*a,731,1.82+.74*S(a,.11,.73),True)
  embers(c,t,87)
  if q>4.59:banner(c,1933-1671*S(q,4.53,6.39),1131,3.62,t,'a3281a','楚')
 else:
  q=t-90.06;v=S(q,.24,2.89)
  night.hedge(c,t,q)
  box(c,grad(0,356,0,961,'d8a75b','9b4929','572e25'),0,337,1600,600)
  # The two tracks that shared a road drift apart. The river fills the seam.
  for k in (-1,1):
   poly(c,'0f4247' if k<0 else '7e1c15',[(800,338),(800+814*k,338),(800+810*k,975),(800,975)],.57)
   for i in range(18):
    h=(i/18)**1.76;y=337+614*h
    stroke(c,F,(800,y),(800+k*906,y),.6+h*1.88,0,.65)
    x=800+821*k*(i/17)
    stroke(c,F,(800+141*k*(i/17),337),(x+k*94,951),1.4,0,.47)
  for k in (-1,1):
   for i in range(30):
    u=(.57*q+i*.03334)%1
    x=801+k*(65+592*v)*u**1.34+(i%2)*21
    y=351+561*u*u
    with at(c,x,y,.2+1.8*u,k*(-.38-.23*v)):
     oval(c,K,0,0,4,11);box(c,Y,-3,12,6,4)
  pts=[]
  for j in range(69):
   u=j/68;h=86+561*u
   x=792+u*121*sin(7*u)+34*u*sin(27*u)
   y=338+644*u
   pts.append((x,y,h*v))
  shape=[(x+w,y)for x,y,w in pts]+[(x-w,y) for x,y,w in pts[::-1]]
  poly(c,grad(0,338,0,934,'ffedac','c36132','6e1613'),shape);line(c,Y,4,shape)
  for i in range(132):
   u=(i*.444+t*.47)%1
   x,y,w=pts[int(u*68)];x+=w*.95*sin(i*88);stroke(c,W,(x,y),(x+57*u,y),1+3*u,.32,.67)
  for k in (-1,1):
   duet.duel(c,t,800+k*(144+461*v),718,1.13+.73*v,k<0,v)
   letters(c,'楚' if k<0 else '汉',800+k*(226+256*v),255,171,F,0,edge=4,op=S(q,1.16,1.75))
def ford(c,t):
 q=t-93.18;a=lin(q,0,3.14)
 sky(c,'102834','b0624d','ffe68a');sun(c,916,311,237,False)
 clouds(c,t,165*q,244,.84,W,.42)
 peaks(c,533,131*a,265,('192e37','515153','c5865b'),28)
 water(c,t,921,428,958,True)
 skiff(c,t,973-88*a,544,217)
 birds(c,t,1117+281*a,159,1.09,6)
 poly(c,D,[(-40,691),(146,679),(319,642),(624,661),(798,711),(670,733),(800,889),(960,947),(-36,957)])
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
  streamer(c,2024-490*v,526,1004*v+1,30,t,P,.2,178)
  streamer(c,2024-490*v,539,1180*v+1,11,t,A,2,152)
 rushes(c,t,-209*a,953,1.63);inscription(c,'楚','乌江','',147,153)
def doors(c,t):
 q=t-96.32
 night.lacquer(c,t,S(q,.1,2.8))
 duet.throne(c,t,q)
 for k in (-1,1):
  if k==1:
   stamp(c,'汉',927,235,49,1-S(q,2.52,3.13))
  for i in range(4):
   u=i/4
   a=S(q,1.21+i*.19,1.69+i*.19)
   x=800+k*(267+517*u)
   y=569+227*u
   duet.vassal(c,x,y,.88+.73*u,k,i,a)
   if a>0:seals(c,t,q,k,x,y-207-211*u-65*(1-a),(.32+.46*u)*a,.03*k,'王')
 if t<99.31:inscription(c,'汉','关中','',180,156)
 else:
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
   streamer(c,820+1498*a,495-364*a,3581*a+1,17+406*a,t,'fff0c3',3,184*a)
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
  portrait(c,t,358,367,2.08,.23-.34*S(q,0,1.28),beard=True)
  v=S(q,.96,1.7)
  if v>0:streamer(c,1931,417,2461*v+1,58+209*v,t,'ffefc4',.9,129)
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
  portrait(c,t,1421-73*v,383,2.06,.15+.19*v,-1,False,True)
def puppet(c,t):
 q=t-110.22;v=S(q,1.34,4.86)
 chart.theatre(c,t,v)
 for k in (-1,1):
  for j in range(4):
   x=800+k*(244+j*114+108*v)
   y=601+j*73
   box(c,'241920',x-101,y,202,136)
   stroke(c,Y,(x-101,y),(x+101,y),3,1)
   cast.audience(c,t,x,y,.98+.31*j,k,j)
 # An articulated shadow on a lacquer screen. Five strings meet a moving crossbar.
 with at(c,792+40*sin(q*1.6),582-118*v-31*sin(q*4),1+1.19*v,-.14*sin(4*q)):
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
 chart.heaven(c,t,q)
 # The three shafts of light resolve into the central axis of the palace.
 for j,(x,y,col,word) in enumerate([(341,352,'1f4348','蜀'),(800,239,'712a21','魏'),(1263,363,'3d4941','吴')]):
  a=S(q,j*.34,j*.34+.49)
  if a:
   x=L(x,800,v);y=L(y,313,v)
   glow(c,x,y,296,'fbe2a0',.23*a)
   poly(c,col,[(x-79,y-154),(x+79,y-154),(x+78,y+121),(x,y+88),(x-78,y+121)],a*(1-v))
   line(c,Y,2.6,[(x-69,y+84),(x-69,y-145),(x+69,y-145),(x+69,y+84)],a*(1-v))
   poly(c,col,[(x-130,y+211),(x+130,y+211),(x+274,729),(x-265,729)],.94)
   for n in range(12):
    w=111+n*8;u=y+259+n*9
    stroke(c,Y,(x-w,u),(x+w,u),1.6,1,.72)
   glow(c,x,y-66,105,D,.33)
   hall(c,x,y+254,.66*a)
   if v<.98:
    letters(c,word,x,y-66,116,F,0,op=a*(1-v),edge=7)
   cast.triad(c,x,y+349,j,t)
 ridge(c,0,688)
 k=S(q,1.13,1.88)*(1-S(q,4.07,4.71))
 if k>.01:
  z=(.54+.69*k)*(1+.29*S(q,2.1,4.31));y=922-325*k
  cup(c,800,y,z)
  for j in range(3):
   a=.49*j+t*.59
   x=800+105*z*cos(a*2.55)
   oval(c,Y,x,y+10*sin(a*3),16,8)
   for i in range(4):
    points=[]
    for h in range(16):
     u=h/15
     points.append((x+15*sin(u*9+j+t*5)+u*47*cos(u*4+t+i),y-u*158))
    line(c,F,2+2*i,points,.21*k)
 if q>4.19:
  h=S(q,4.19,5.56)
  for k in (-1,1):
   with at(c,800+k*(1479-965*h),1045,-k,0,1):
    banner(c,0,0,2.89,t,'8e261c')
  cast.successor(c,801,877,.1+1.87*h,t)
  embers(c,t,88)
  if t>122:
   streamer(c,2114-1629*S(t,122,122.6),71,1729,236,t,'9c271d',1,75)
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
