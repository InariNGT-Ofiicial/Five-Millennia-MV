"""The first witnesses. Each figure has its own joints and silhouette."""
from ink import *
LIT='ffe5a1'
RUSSET='8a3021'

def clans(c,t,k,u):
 # West bank: a broad fur mantle and branching antlers.
 if k<0:
  with at(c,2,0,2.14,.045*sin(t*4)):
   poly(c,D,[(-102,7),(-68,-117),(-54,-148),(-11,-167),(31,-159),(85,-136),(101,-2)])
   poly(c,'174d51',[(-87,-18),(-36,-111),(11,-76),(53,-102),(83,11)])
   for j in (-1,1):
    with at(c,0,-161,j,.16-.17*u,1):
     line(c,D,11,[(12,-17),(32,-43),(67,-47),(88,-83),(84,-98)])
     line(c,D,7,[(22,-30),(49,-62),(49,-91)])
     line(c,D,6,[(63,-48),(64,-76)])
     line(c,Y,3,[(10,-21),(32,-47),(66,-51),(84,-85)])
     stroke(c,HIDE,(50,-60),(50,-97),5)
     stroke(c,Y,(82,-80),(100,-112),6)
   with at(c,7,-171,1,.07-.19*u):
    oval(c,K,0,-7,34,38)
    poly(c,'1d3032',[(-29,-28),(22,-37),(43,-8),(39,4),(27,12),(19,37),(-33,24)])
    line(c,Y,4,[(-34,-17),(9,-22),(29,-17)])
    for m in range(9):
     x=m*7-28
     stroke(c,'40514a',(x,-12),(x-7,52+12*cos(m)),5)
   # Jagged pelt.
   for i in range(18):
    x=i*10-89;y=-115-32*cos(x*.018)
    poly(c,'172c2b',[(x,y-16),(x+15,y-12),(x+18+9*cos(i+t*5),y+42+21*cos(i*7)),(x-12,y+28)])
    stroke(c,'79a79a',(x-9,y-2),(x+7,y+33),7)
    stroke(c,Y,(x-9,y-3),(x+5,y+8),3)
   for k0 in range(3):
    line(c,Y,3,[(-44,-75+k0*11),(5,-48+k0*11),(54,-77+k0*11)])
   with at(c,67,-132,1,-.12-.9*u):
    oval(c,D,0,0,25);oval(c,D,33,41,18)
    stroke(c,D,(0,0),(38,45),48,.76)
    stroke(c,'284945',(6,7),(31,43),28,.55)
    stroke(c,D,(25,44),(92,14),31,.6)
    for j in range(3):stroke(c,'997449',(57+7*j,17-4*j),(68+j*7,36-j*4),3,1)
    stroke(c,Y,(38,27),(78,9),5)
    poly(c,D,[(79,12),(92,-2),(109,-6),(112,12),(99,20),(82,19)])
    for j in range(4):stroke(c,HIDE,(103,4+j*3),(116-j*2,1+j*3),3.4)
 else:
  # East bank: a narrow golden headdress, white braids, long trailing sleeve.
  with at(c,-13,1,-1.97,.09-.18*u,1.97):
   poly(c,K,[(-114,9),(-68,-120),(-18,-159),(23,-161),(67,-132),(84,13)])
   poly(c,'d49a3d',[(-95,0),(-59,-121),(-11,-149),(52,-128),(84,14)])
   poly(c,'6c221c',[(-44,-116),(25,-136),(16,-21),(-61,-9)])
   for j in range(5):
    stroke(c,LIT,(-59+j*8,-72),(-89+j*8,-2),4,.6)
   with at(c,43,-112,1,-.54-.31*sin(t*5)):
    poly(c,'52201e',[(-22,-4),(27,-19),(103,-5),(95,106),(51,62),(37,13)])
    poly(c,'e8ac43',[(7,-11),(88,0),(71,88),(39,32)])
    line(c,W,3,[(70,-3),(72,76),(93,96)])
    for i in range(4):stroke(c,D,(91,6+i*4),(131,1+i*3),5)
   oval(c,'291d20',4,-177,24,33)
   poly(c,'55291e',[(-23,-159),(-32,-211),(-21,-216),(0,-243),(29,-217),(27,-153)])
   for j in range(-3,4):
    x=15*j;h=-216-42*cos(.58*j)
    poly(c,'e1a745',[(x*.31-8,-174),(x-7,h+19),(x,h),(x+8,h+23),(x*.31+7,-179)])
    stroke(c,W,(x*.31,-177),(x,h+5),2.3)
   line(c,LIT,6,[(-27,-177),(29,-181)])
   for i in range(3):
    x=-21+i*7
    line(c,'edd083',5,[(x,-173),(x-4,-116,x-29-9*cos(i+t*4),-87,x-39,-63)])
    oval(c,RUSSET,x-39,-63,5)
   for r,z in ((26,LIT),(21,K),(13,'c65319')):
    oval(c,z,3,-96,r)
   for i in range(12):
    a=TAU*i/12;stroke(c,LIT,(3+26*cos(a),-96+26*sin(a)),(3+36*cos(a),-96+36*sin(a)),3)
HIDE='c39156'

def watcher(c,t,u):
 # Solid shins, short hide skirt, close-cropped crest, streaming black locks.
 p=.18*sin(4*t)
 for s in (-1,1):
  with at(c,0,0,s,0,1):
   line(c,D,25,[(12,-79),(38,-47),(49,0)])
   stroke(c,'944229',(28,-50),(44,-10),11)
   poly(c,D,[(37,1),(79,2),(79,-5),(55,-13),(39,-15)])
   for i in range(4):stroke(c,'c27b3a',(28+i*2,-41+i*7),(49+i*2,-46+i*7),2)
 poly(c,D,[(-31,-102),(31,-102),(61,-53),(21,-61),(0,-42),(-27,-59),(-63,-44)])
 poly(c,'b64623',[(-32,-99),(28,-97),(44,-67),(4,-77),(-21,-54),(-16,-73),(-54,-58)])
 for i in range(8):
  stroke(c,Y,(-25+7*i,-88),(-36+10*i,-56+7*sin(i)),2.3)
 with at(c,0,-90,1,-.06-.089*u):
  poly(c,D,[(-26,3),(-54,-54),(-26,-75),(-14,-84),(13,-84),(44,-62),(31,-12),(27,4)])
  for j in (-1,1):
   with at(c,0,-6,j,0,1):
    poly(c,'944025',[(3,0),(4,-59),(26,-68),(42,-55),(25,-24)])
    stroke(c,'bd5e29',(4,-39),(34,-51),4)
    stroke(c,'b14e29',(5,-51),(28,-62),7)
    line(c,LIT,1.9,[(12,-78),(38,-63),(45,-54)])
  line(c,K,18,[(-35,-57),(-69,-5),(-115,-14+11*cos(t*5))])
  stroke(c,'da7432',(-35,-53),(-68,-7),11,.5)
  stroke(c,'994526',(-74,-1),(-116,-12+11*cos(t*5)),6)
  oval(c,D,-118,-13+11*cos(t*5),10,12)
  box(c,K,-34,-6,63,17)
  stroke(c,HIDE,(-33,-1),(28,0),4,1)
  with at(c,2,-97,1,-.13-.14*u):
   oval(c,D,0,0,21,24)
   poly(c,D,[(-25,-7),(-12,-32),(11,-38),(21,-16),(25,-7)])
   line(c,Y,4,[(-22,-5),(11,-8),(22,-4)])
   for i in range(6):
    x=-92-21*sin(i*72)-61*u
    p=[(-12,1+i*3),(-48,-18+i*5,-55,42+9*i,x,4+31*sin(i*.32+t*6))]
    line(c,D,7,p);line(c,'864725',1.2,[(p[0][0],p[0][1]-2),p[1]])
  with at(c,29,-55,1,-.26-1.02*u):
   line(c,D,23,[(-6,0),(53,13),(99,-6)])
   oval(c,D,1,0,17)
   stroke(c,'ab4622',(5,-3),(52,9),17,.6)
   stroke(c,'963d21',(48,9),(98,-10),14,.64)
   line(c,LIT,2,[(1,-14),(51,1),(97,-16)])
   for i in range(4):stroke(c,Y,(65+i*5,-3-i*2),(69+i*5,13-i*2),2)
   with at(c,102,-6,1,-.49):
    oval(c,D,4,0,13,10)
    for i in range(4):stroke(c,D,(8,-7+i*4),(27+4*sin(i),-8+i*4.5),4,.65)
    stroke(c,D,(2,-8),(16,-19),5)
def ferryman(c,t,u):
 # Wet straw matting hangs in two tiered layers. The forward leg bends into a gust.
 energy=sin(t*7)
 for x,d in ((-15,-59),(19,46)):
  knee=(d*.79+17,-35+5*energy)
  line(c,K,18,[(x,-76),knee,(d,-3)])
  stroke(c,'a56135',knee,(d,-4),7)
  for i in range(3):
   xx=(d-knee[0])*(i+1)*.25+knee[0]
   stroke(c,HIDE,(xx-9,-32+i*7),(xx+8,-36+i*7),2.9,.95)
  stroke(c,K,(d-6,-3),(d+19,-3),11,1)
 with at(c,0,-41,1,.061+.056*energy):
  poly(c,'34291f',[(-66,7),(-55,-66),(17,-117),(49,-85),(42,-21),(17,-30),(6,2),(-21,-4)])
  stroke(c,'7d482b',(34,-86),(56,-54),19,1)
  stroke(c,K,(35,-79),(53,-56),11,1)
  oval(c,K,6,-112,23,27)
  poly(c,K,[(5,-149),(37,-96),(33,-78),(16,-78)])
  for k in range(2):
   n=27 if k else 21
   for i in range(n):
    q=i/(n-1)
    x=6+(q-.51)*(76 if k else 49)
    y=-118+29*abs(q-.5)-9*energy if k else -80
    X=-118+170*q+(8+3*i%7)*sin(t*6+i*.17)
    Y0=y+55+11*cos(i*68)+(11 if not k else 0)
    stroke(c,('744325','9f7133','c1924a','d69d4d')[i%4],(x,y),(X,Y0),11,.54)
    stroke(c,'f1ca78',(x-2,y),(X-1,Y0-5),1.9)
  with at(c,8,-128,1,.093*energy):
   poly(c,'332018',[(-87,0),(-11,-39),(9,-42),(74,3)])
   for j in range(-12,13):stroke(c,'bb7e33',(j*.77,-42),(j*6.5,1),3)
   stroke(c,Y,(-91,-2),(76,1),4,1)
 x=80-7*energy
 stroke(c,K,(57,0),(x+26,-218),7,1)
 stroke(c,Y,(54,0),(x+23,-218),2,1)
 line(c,K,14,[(45,-123),(61,-92),((57+x+26)*.51,-109)])
 for j in range(3):stroke(c,HIDE,((56+x+26)*.51-4,-114+4*j),((57+x+26)*.51+7,-113+4*j),3,1)

def pilgrim(c,t,ground):
 # Alternating contacts in bank / trunk coordinates, the first landing on wood at 21.93.
 contacts=[(20.16,-433,-190),(20.45,-386,-196),(20.75,-356,-126),
           (21.04,-244,-122),(21.34,-199,-47),(21.63,-84,-32)]
 for i in range(7):contacts.append((21.93+.253*i,(-1)**(i+1)*21,45+82*i))
 n=max(1,max(i for i,v in enumerate(contacts) if v[0]<=t))
 start,ax,az=contacts[n-1];now,bx,bz=contacts[n]
 end,cx,cz=contacts[n+1] if n+1<len(contacts) else (23.71,21,599)
 step=lin(t,now,end) if t>=20.45 else 0
 swing=S(step,.035,.955)
 arc=sin(pi*swing)
 k=1 if n%2 else -1
 # A print can glow only after that particular foot touched the bark.
 for i in range(6,n+1):
  stamp,xx,zz=contacts[i]
  px,py,f=ground(xx,zz)
  if py>965:continue
  glow=S(t,stamp,stamp+.11)
  with at(c,px,py,f,0,f*.62):
   oval(c,'d88a3e',0,1,13,18,.7*glow)
   oval(c,Y,0,-5,11,11,glow)
   oval(c,'fff6c6',0,9,8,7,glow)
   for d in range(5):oval(c,W,4*d-8,-17+cos(d*1.3)*2,1.8,2.9,glow)
 foot={k:ground(bx,bz),-k:ground(L(ax,cx,swing),L(az,cz,swing),17*arc)}
 # The pelvis travels between planted feet without stopping at each heel strike.
 stride=L(swing,step,.73*S(t,20.44,20.76))
 x,y,scale=ground(.5*(bx+L(ax,cx,stride)),.5*(bz+L(az,cz,stride)))
 s=1.17*scale
 r=k*cos(step*pi)*S(t,20.44,20.78)
 turn=1-S(t,21.43,22.13)
 with at(c,x,y,s):
  oval(c,D,0,1,42,8,.36)
  # Knees trace an arc but both soles use the same projection as the prints.
  for side in (-1,1):
   px,py,f=foot[side]
   xx=(px-x)/s;yy=(py-y)/s
   hip=(side*(12-8*turn),-44-3*arc)
   ankle=(xx,yy-5)
   knee=(.52*xx+side*(6+6*arc)*(1-turn)+turn*(7+5*arc),.45*yy-22-4*arc)
   for a,b in [(hip,knee),(knee,ankle)]:
    stroke(c,'43302a',a,b,14,.94)
    stroke(c,LIT,a,b,4,.82)
   for j in range(3):
    tx,ty=vec(knee,ankle,(j+1)/4)
    stroke(c,RUSSET,(tx-6,ty-3),(tx+6,ty+2),2,1)
   oval(c,'542821',xx+3*turn,yy-4,11+turn*2,6)
   stroke(c,LIT,(xx-8,yy),(xx+9+6*turn,yy),1.8,1)
  with at(c,0,-44-3*arc,1-.12*turn,.047*r+.064*turn,1):
   poly(c,'69241c',[(-46,2),(-24,-42),(-31,-62),(-15,-80),(18,-81),(30,-63),(23,-45),(40,4),(2,17)])
   poly(c,'da5324',[(-34,-6),(-18,-49),(-23,-67),(16,-72),(13,-34),(28,1),(-8,9)])
   line(c,LIT,2,[(-41,1),(-10,9),(32,4)])
   for k in (-1,1):
    with at(c,k*21,-58,k,.51*r-.11*k,1):
     poly(c,'952d1d',[(-5,-11),(14,-12),(28,9),(19,34),(3,26)])
     stroke(c,LIT,(4,18),(27,25),4,1)
     oval(c,HIDE,21,33,6,9)
   with at(c,4*turn,-95,1,.08*sin(t*4)):
    oval(c,HIDE,-23,4,6,9);oval(c,HIDE,23,4,6,9)
    oval(c,D,0,-7,28,31)
    if turn:
     poly(c,HIDE,[(28,0),(29+7*turn,5),(24+5*turn,8),(23,14),(18,16),(22,4)],turn)
     oval(c,HIDE,20,6,5,7,turn)
    for k in (-1,1):
     with at(c,k*22,-29,k,.21*k,1):
      c.arc(2,-6,11,0,TAU);tint(c,K);c.set_line_width(9);c.stroke()
      oval(c,Y,0,2,8,4);oval(c,'b5261b',0,1,4,3)
      stroke(c,Y,(0,4),(7,23),2,1)
      oval(c,LIT,8,24,2)
    for j in range(7):
     line(c,'855b39',1.3,[(-19+j*4,-26),(-23+j*5,-11,-12+j*4,4,-7+j*2,11)])
    # One braid, basket and a pair of medicinal leaves.
    for j in range(6):
     oval(c,K,2-14*turn+3*sin(4*t+j*.41),15+6*j,7-j*.55,6)
    oval(c,'bf4e1e',2-14*turn+3*sin(4*t+2),47,5,3)
   for k in (-1,1):stroke(c,HIDE,(k*21,-68),(k*11,-24),5,1)
   poly(c,'834427',[(-23,-41),(24,-42),(19,-2),(-17,-2)])
   for j in range(5):
    stroke(c,HIDE,(-21+j,-38+7*j),(20-j,-38+7*j),4,1)
    stroke(c,LIT,(-17+8*j,-39),(-13+7*j,-2),1.6,1)
   for j in range(4):
    with at(c,9+2*j,-40,1,.16*j+.14*sin(6*t)):
     poly(c,'77aa67',[(0,0),(-3,-17),(1,-28+j*4),(5,-18)])
     stroke(c,Y,(0,0),(1,-19),1.3)
