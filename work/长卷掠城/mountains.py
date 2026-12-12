"""Carved ridges and waterways. All far silhouettes are drawn from the same terrain in moving cameras."""
from ink import *
def sky(c,a,b,d):
 box(c,grad(0,-40,0,965,a,(.62,b),d),-30,-90,1660,1090)
def sun(c,x,y,r,hot=True,ink=0):
 h,z=('d9311e','f88338') if hot else ('fffbcc','f1ac41')
 with at(c,x,y,r/263):
  halo=Y if hot else W
  for j in range(4):
   c.arc(0,0,269+j*4+j*j*2,0,TAU);tint(c,halo,.62-j*.115);c.set_line_width(1.7 if j<2 else .9);c.stroke()
  oval(c,grad(0,-242,0,225,h,z),0,0,263)
  for j in range(60):
   a=j*.192+ink
   u=224+36*(.5+.5*sin(33*j))
   c.arc(0,0,u,a,a+.18+.35*(j%4));tint(c,'ffde83',.2);c.set_line_width(1.2);c.stroke()
  for i in range(18):
   dy=124+i*8;w=sqrt(max(0,263*263-dy*dy))
   stroke(c,halo,(-w,dy),(w,dy),3*abs(sin(i*3.8)),0,.38)
def pine(c,x,y,s,h):
 with at(c,x,y,s):
  stroke(c,h,(0,0),(2,-45),3)
  for j in range(5):
   d=15-j*2;u=-11-6*j
   poly(c,h,[(-d,u+3),(-d*.61,u-3),(1,u-11),(d*.34,u-7),(d,u+2),(5,u)])
@lru_cache(32)
def ridgeline(seed,height,ink,lit,gilt,trees):
 # Keep terrain art resident. The scroll may pan across this 3200-unit slab.
 rng=random.Random(seed)
 f=cairo.ImageSurface(cairo.FORMAT_ARGB32,3840,round(height*1.2)+445)
 c=cairo.Context(f);c.scale(1.2,1.2);c.translate(0,height+80)
 phases=[rng.random()*TAU for _ in range(9)]
 def gradZ(x):
  z=.36
  for j,p in enumerate(phases):
   z+=sin(x*(.0045*2.094**j)+p)*.263*.545**j
  return -max(0,z)*height
 pts=[(i,gradZ(i)) for i in range(0,3210,3)]
 poly(c,grad(0,-height*.76,0,76,ink,blend(ink,lit,.04),lit),pts+[(3220,321),(0,321)])
 c.save();c.clip_extents()
 path(c,pts+[(3220,321),(0,321)]);c.clip()
 for j in range(0,len(pts),3):
  x,y=pts[j];r=rng.random();rise=(pts[max(0,j-2)][1]-y)
  dy=(.09+.4*r)*height
  d=(-1+2*sin(x*.0049+seed))*dy*.51
  h=lit if rise>0 else ink
  poly(c,h,[(x,y-2),(x+34*r,y-5),(x+15+d*.4,y+.37*dy),(x+d,y+dy),(x+d*.36,y+dy*.34)],.25+r*.55)
  for a in (0,3,9):
   stroke(c,gilt if rise>3 else ink,(x+a,y+r*9),(x+d*.6+a+8*r,y+dy*(.24+a*.04)),rng.uniform(.5,2.5),0,.16+.33*r)
 c.restore()
 line(c,gilt,1.25,pts,.73)
 for j in range(0,len(pts)-4,3):
  if pts[j][1]-pts[j+3][1]>4:stroke(c,gilt,pts[j],pts[j+3],rng.uniform(1,3))
 if trees:
  for i in range(280):
   x=rng.uniform(0,3200);h=rng.uniform(.1,.62)
   if sin(x*.045)+sin(x*.011)>.42:pine(c,x,gradZ(x)+6,h,ink)
 return f
def peaks(c,y,scroll,height,palette,seed=15,trees=False):
 f=ridgeline(seed,height,*palette,trees)
 with at(c,-784-scroll,y-height-80,1/1.2):
  c.set_source_surface(f);c.paint()
def horizon(c,t,mv,base,dramatic=0,offset=0):
 palettes=[('909572','dec17f','f4cf86'),('52746a','96a17d','efcc80'),('235252','6c9078','d5ad62'),('102c34','326466','dea75e')]
 if dramatic==1:palettes=[('944335','e59e59','f7bc60'),('5e3530','ac5e3c','e1a055'),('282a2a','684132','b76535'),('13252a','34352d','b04726')]
 if dramatic==2:palettes=[('698983','a5aa81','c5ba80'),('355f63','85a48a','c9ba82'),('143c49','527d72','c8aa66'),('0d2d36','235152','bb9658')]
 peaks(c,base-145,mv*.09+offset,289,palettes[0],14)
 peaks(c,base-81,mv*.20+offset,366,palettes[1],8)
 clouds(c,t,-mv*.14-340,base-149,.48,'ffe2a8',.25,84)
 peaks(c,base-28,mv*.32+offset,278,palettes[2],12,True)
 peaks(c,base+11,mv*.45+offset,201,palettes[3],17,True)
def water(c,t,x,base,end,red=False):
 box(c,grad(0,base,0,end,*(['ecaa5b','bb4b28','492d26'] if red else ['e9be7b','51827b','163740'])),0,base,1600,end-base)
 rng=random.Random(4)
 for j in range(592):
  d=rng.random()**1.7
  xx=rng.uniform(-140,1740)+sin(t*1.5+j)*17*(d+.5)
  y=base+(end-base)*d+2*cos(j+t*2)
  length=rng.uniform(6,130)*(.45+d)
  light=abs(xx-x)<(.5+rng.uniform(.36,.74)*d)*242
  col=W if light else (K if j%3 else Y)
  stroke(c,col,(xx-length*.55,y),(xx+length*.45,y-.5),(.77+d*5)*(.59+.29*sin(j+t*4)),.25,.8 if light else .34)
def trail(c,t,x,y,w):
 for i in range(3):
  line(c,W,1.7,[(x-.53*w,y+i*2),(x-.45*w,y+i*2+2,x+.28*w,y+5+i*2,x+.48*w,y+i*2-.5)],.66)
 for j in range(21):
  u=((t*(.47+.12*cos(66*j))+j*.61)%1)
  xx=x+w*(.43-u*.94)
  yy=y+u*(8+11*cos(8*j))+3*sin(7*u+2*t+j)
  stroke(c,'ffe4a5',(xx,yy),(xx-w*u*.24,yy+2),max(.9,w*.006)*(1-u),.08,.8)
def skiff(c,t,x,y,w,flag=False,h=K):
 with at(c,x,y,w/140,sin(t*3.4+x/105)*.017):
  poly(c,h,[(-78,-18),(-35,-8,36,-8,80,-22),(55,-1),(-56,0)])
  poly(c,h,[(-39,-11),(-35,-35,-25,-37,-22,-35),(18,-36),(25,-35,31,-27,34,-12)])
  stroke(c,Y,(-37,-30),(27,-35),2.1)
  line(c,GOLD,1,[(-72,-16),(-19,-7,28,-13,73,-20)])
  for j in range(5):stroke(c,'99734c',(-28+j*12,-33),(-34+j*13,-11),1.6)
  box(c,h,42,-35,5,21);oval(c,h,44,-38,3.5)
  line(c,h,1.9,[(45,-31),(30+19*cos(3*t),5+3*cos(t*3))])
  if flag:
   stroke(c,h,(-18,-14),(-18,-71),2.7,.52)
   streamer(c,-18,-70,56,15,t,R,x,3)
 trail(c,t,x,y,w)
GOLD='d79f56'
def royal(c,t,x,y,w,flags=True):
 with at(c,x,y,w/716,sin(t*3.4)*.012):
  if flags:
   for j in range(3):
    xx=61*j-273;yy=-280-54*j
    stroke(c,K,(xx,-85),(xx,yy-19),5,1)
    streamer(c,xx,yy,178-j*13,49,t,R,j*4,-5)
    oval(c,Y,xx,yy-13,5)
  from vessel import boat
  boat(c,t)
  poly(c,K,[(-310,-4),(239,-6),(232,2),(-284,2)])
  stroke(c,W,(-288,1),(247,-3),4)
 trail(c,t,x,y,w*.88)
def ridge(c,x,y,w=1620,sc=1):
 box(c,D,-30,y,1660,max(0,970-y))
 shift=x%1960
 for j in range(164):
  u=(j*91.33+shift)%1960-184
  h=.46+.39*cos(83*j)
  dy=(1+sin(9*j))*33
  stroke(c,Y if j%4 else '9bb491',(u,y+dy*sc),(u+126*h*sc,y+dy*sc-4),h*3.6*sc,0,.56)
 line(c,Y,2,[(-1,y),(1601,y)])
def rushes(c,t,offset,base,scale):
 for k in range(14):
  x=(k*243.38+offset) % 2400-590
  size=scale*(.55+.31*sin(k*25)+.27*cos(9*k))
  with at(c,x,base,size):
   for j in range(8):
    dx=-25-73*sin(51*j+t*1.4);h=-95-83*sin(k*22+j*83)
    poly(c,K,[(j*4,20),(j*4-3,9,j*5+dx*.23,h*.85,dx,h),(j*5+dx*.15,h*.7,j*4+7,-55,j*4+8,20)])
    if j%2==0:
     line(c,K,2,[(j*4,4),(j*4-3,0,j*5+dx*.23,h*.85,dx,h),(dx-21,h-35)])
     stroke(c,K,(dx,h),(dx-21,h-35),8)
