"""Chang'an. Solid hipped roofs, raised eaves and post-and-beam fronts in the avenue's projection."""
from ink import *

@lru_cache(512)
def materials(i,brightness):
 q=brightness/64
 tiles=('183939','1d3638','2a4e48','18383e','233e43')
 light=('e18b1d','eca52e','ffce44','e99621','efa528')
 return (blend(tiles[i],light[i],q),blend('285556','ffd94f',q),blend('132d31','a85318',q),
         blend('d79c58','ffef9c',q),blend('a1391d','d6631b',q),blend('d57232','fff189',q),
         blend('46211a','953512',q),blend('0b1d22','612413',q),blend('4c7068','fff7a0',q))

@lru_cache(4)
def rib_stops(n):
 def ends(u,s0,s1):
  v=abs(u);a=2 if u<0 else 3;step=-1 if u<0 else 1
  if v<=s0:return 2,3,.5+.5*u/s0
  if v<=s1:return a,a+step,(v-s0)/(s1-s0)
  return a+step,a+2*step,(v-s1)/(1-s1)
 return tuple((ends(2*i/n-1,.5,.81),ends(2*i/n-1,.6,.88)) for i in range(1,n))

def precinct(c,t,P,mag,eye,quad,zmin):
 cx,cz,ch=eye
 # Lay every courtyard before any building. Its paving must never overpaint a roof.
 queue=[]
 for row in range(9,-1,-1):
  base=row*253;back=base+238
  if back<=zmin:continue
  if P(0,back,81)[1]>1320:continue
  front=max(base,zmin)
  for side in (-1,1):
   for col in range(6):
    x=side*(101+267*col);xx=x+side*245
    # A whole parcel can leave only after its last corner has left the gate.
    l,r=sorted((x,xx))
    if min(P(l,back)[0],P(l,front)[0])>2000 or max(P(r,back)[0],P(r,front)[0])< -400:continue
    tile=(31*row+3*col+side)%5
    wave=173.87+col*.39+abs(row-7)*.106
    q=S(t,wave,wave+.72)
    col0=blend(('254749','325654','557263','465e42','224844')[tile],
               ('d87d21','c6661c','eca332','c5691b','e79b2c')[tile],q)
    quad(x,xx,front,back,col0)
    line(c,blend('a38b60','fdde70',q),1.3,[P(x,front),P(x,back),P(xx,back),P(xx,front),P(x,front)])
    # Each listed volume is permanent. Lower ranges flank one taller gatehouse.
    for j in range(3):
     salt=row*7+col*31+side*13+j*37
     z=base+(40,118,195)[j]+3*cos(salt)
     depth=(24,27,26)[j]
     if z+depth<=zmin:continue
     tower=j==2 or (j==0 and (row+col)%4==1)
     w=(58 if tower else 86)+9*sin(salt*4)
     mx=x+side*(87+6*cos(salt) if tower else 119+9*sin(salt))
     ht=24+3*(salt%3) if tower else 17+3*(salt%3)
     queue.append((z,abs(cx-mx),mx,w,depth,ht,tower,tile,q))
     if tower:
      mx=x+side*198
      queue.append((z,abs(cx-mx),mx,33,19,14,False,(tile+3)%5,q))
 # North of the gate, the halls occupy the same ground plane and have complete roofs as well.
 for i in range(5):
  z=3140-122*i
  quad(-890,890,z,z+113,'933720' if i%2 else '50241a')
  for j in range(-4,5):
   queue.append((z+56,abs(cx-j*180),j*180,77,43,33,j==0,(j+i)%5,S(t,175.7,177.3)))
 queue.sort(reverse=True)
 # Keep the distant wall, its capstones and its halls between the two districts.
 wall=True
 for z,_,x,w,d,h,tower,tile,q in queue:
  if wall and z<2510:
   wall=False
   poly(c,'6f281b',[P(-1790,2510),P(1790,2510),P(1790,2510,42),P(-1790,2510,42)])
   quad(-1790,1790,2510,2580,'294845',42)
   line(c,'fab657',3,[P(-1790,2510,41),P(1790,2510,41)])
   north_portal(c,P,mag)
   for j in range(-7,8):
    height=43 if j==0 else 27
    house(c,P,mag,eye,j*224,2547,99 if j==0 else 65,39,height,True,materials(j%5,0),40)
  house(c,P,mag,eye,x,z,w,d,h,tower,materials(tile,round(q*64)))

def north_portal(c,P,mag):
 # Recessed gateways keep their thresholds aligned with the avenue.
 z=2509;k=mag(z)
 def strip(x1,x2,y1,y2,h):
  poly(c,h,[P(x1,z,y1),P(x2,z,y1),P(x2,z,y2),P(x1,z,y2)])
 strip(-1480,1480,0,3,'412322')
 strip(-1480,1480,34,37,'361e1c')
 strip(-1480,1480,39,42,'d17834')
 if k>.44:
  for j in range(-23,24):
   x=21*j
   line(c,'99452d',.95*k,[P(x,z,7),P(x-3,z,32)],.62)
  for j in range(5):line(c,'56241c',.74*k,[P(-468,z,6+6*j),P(468,z,6+6*j)],.7)
 for j in range(-2,3):
  x=j*35;r=14-2*abs(j);h=30-2*abs(j)
  strip(x-r-2,x+r+2,0,h+2,'331d1b')
  strip(x-r,x+r,0,h,'ae421f')
  for s in (-1,1):
   u=x+s*(r-1)
   line(c,'ffcf6b',max(.65,1.05*k),[P(u,z,1),P(u,z,h)])
  strip(x-r+2,x+r-2,0,h-3,'0b2024')
  strip(x-r-3,x+r+3,h,h+1.5,'ebaf53')
  if j:
   strip(x-r+3,x+r-3,0,h-6,'862f19')
   line(c,D,.86*k,[P(x,z,0),P(x,z,h-5)])
   if k>1:
    for a in (-3,3):
     for y in range(5,h-6,5):oval(c,'f4a24d',*P(x+a,z,y),.71*k)
  else:
   poly(c,'6a3c27',[P(-12,z,0),P(12,z,0),P(9,z,5),P(-9,z,5)])
   strip(-9,9,5,h-7,'4b6255')
   strip(-9,9,5,9,'eaa241')
 for s in (-1,1):
  for i in range(4):
   x=s*(96+14*i)
   strip(x-3,x+3,34,43,'642015')
   strip(x-4,x+4,42,44,'e49438')
def house(c,P,mag,eye,x,z,w,d,H,tower,m,bottom=0):
 cx,cz,ch=eye
 # Test all extremes, including raised corners, independently of zoom.
 # Deliberately no upper scale limit -- the lens actually flies over these roofs.
 top=bottom+H+(51 if tower else 27)
 if z+d<cz and ch<top:return
 if P(0,z+d,top)[1]>1150 or P(0,z-d,bottom)[1]<-610:return
 l=x-w-4;r=x+w+4
 if min(P(l,z+d)[0],P(l,z-d)[0])>1950 or max(P(r,z+d)[0],P(r,z-d)[0])< -350:return
 k=mag(z)
 roof,lit,shade,brass,red,cream,wood,black,glaze=m
 # Faces are defined in world space. A changing view of the gable reveals the
 # side wall and the roof hip instead of an untextured rectangle.
 def facade(x0,z0,x1,z1,base,ceiling,bays,side=False):
  def F(u,v):return P(x0+(x1-x0)*u,z0+(z1-z0)*u,v)
  a=F(0,base);b=F(1,base);d0=F(0,ceiling);d1=F(1,ceiling)
  poly(c,black if side else wood,[a,b,d1,d0])
  width=hypot(a[0]-b[0],a[1]-b[1])
  if width<2:return
  line(c,red,max(.7,2.8*k),[F(0,base+2),F(1,base+2)])
  # Golden pillars and warm doors, with progressively finer bars and fretwork.
  if width<27:
   line(c,cream,.66,[F(0,ceiling-3),F(1,ceiling-3)])
   return
  if width<90:
   c.new_path()
   for i in range(bays+1):
    c.move_to(*F(i/bays,base+2));c.line_to(*F(i/bays,ceiling))
   tint(c,brass);c.set_line_width(max(.65,1.1*k));c.stroke()
   return
  for i in range(bays+1):
   u=i/bays
   if i<bays:
    lo=u+.17/bays;hi=u+.83/bays
    light=brass if i%3 else red
    poly(c,light,[F(lo,base+4),F(hi,base+4),F(hi,ceiling-4),F(lo,ceiling-4)],.7 if not side else .45)
    if width>200:
     for j in range(1,5):
      v=L(lo,hi,j/5)
      line(c,wood,max(.7,.53*k),[F(v,base+4),F(v,ceiling-4)])
     line(c,wood,max(.8,.74*k),[F(lo,base+7),F(hi,base+7)])
   line(c,red,max(.84,2.55*k),[F(u,base+1),F(u,ceiling)])
   line(c,cream,max(.51,.68*k),[F(u,base+2.6),F(u,ceiling-1)])
   if width>125:
    line(c,brass,1.36*k,[F(u-.18/bays,ceiling),F(u,ceiling-3),F(u+.18/bays,ceiling)])
    line(c,black,2.1*k,[F(u-.096/bays,base+2),F(u+.096/bays,base+2)])
  line(c,black,max(.9,2.6*k),[d0,d1])
  line(c,brass,max(.6,.63*k),[F(0,ceiling-1),F(1,ceiling-1)])

 def storey(w,d,base,height,upper=False):
  walltop=base+height
  x0=x-w+7;x1=x+w-7;z0=z-d+5;z1=z+d-5
  if cx<x0:facade(x0,z0,x0,z1,base,walltop,3,True)
  if cx>x1:facade(x1,z0,x1,z1,base,walltop,3,True)
  if cz<z0:facade(x0,z0,x1,z0,base,walltop,5 if w<70 else 7)
  if cz>z1:facade(x0,z1,x1,z1,base,walltop,5 if w<70 else 7)
  # The underside and both sloping planes share an actual eave. The dark
  # soffit stays in frame even when the camera is below the upper floor.
  e=walltop+1
  peak=e+(13 if not upper else 15)+(.21*d)
  w0=w*.72
  edgeRise=min(d*.27,7.8)
  front=[P(x+u*w,z-d,e+edgeRise*abs(u)**8) for u in (-1,-.81,-.5,.5,.81,1)]
  back=[P(x+u*w,z+d,e+edgeRise*abs(u)**8) for u in (-1,-.81,-.5,.5,.81,1)]
  ridge=[P(x+u*w0,z,peak+edgeRise*abs(u)**10) for u in (-1,-.88,-.6,.6,.88,1)]
  poly(c,black,front+back[::-1])
  if k>.42:
   for plane,zz in ((front,z0),(back,z1)):
    poly(c,black,plane+[P(x1,zz,walltop-1.6),P(x0,zz,walltop-1.6)])
   for index,xx in ((0,x0),(-1,x1)):
    poly(c,black,[front[index],back[index],P(xx,z1,walltop-1.6),P(xx,z0,walltop-1.6)])
  near,far=(front,back) if cz<=z else (back,front)
  # Draw the far plane first. A closer plane occludes it continuously as the lens drops.
  poly(c,shade,far+ridge[::-1])
  line(c,brass,max(.63,1.03*k),far)
  poly(c,roof,near+ridge[::-1])
  # Surface silhouettes of the two triangular hips, backface-culled in the camera plane.
  for index in (0,-1):
   A=front[index];B=back[index];C=ridge[index]
   if ((B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0]))*(1 if index==0 else -1)>0:
    poly(c,lit if index==-1 else shade,[A,B,C])
    line(c,brass,max(.58,1.1*k),[A,B])
    if k>1.1:
     for i in range(1,10):
      u=i*.1
      line(c,glaze,.54*k,[C,P(x+(-w if index==0 else w),z+d*(2*u-1),e+edgeRise)],.66)
  # Ceramic ribs, corner tiles and ridge ornaments appear at their projected size.
  if k>.58:
   for sgn,plane in ((-1,front),(1,back)):
    if sgn*(cz-z)<0 and ch<peak+abs(cz-z)*(peak-e)/d:continue
    alpha=S(k,.58,1.28)
    n=27 if w>70 else 19
    beads=[]
    c.new_path()
    # Sample on each rendered segment so the tile tips remain fixed to the trim.
    for (i,j,u),(a,b,v) in rib_stops(n):
     p0=(L(plane[i][0],plane[j][0],u),L(plane[i][1],plane[j][1],u))
     p1=(L(ridge[a][0],ridge[b][0],v),L(ridge[a][1],ridge[b][1],v))
     c.move_to(*p0);c.line_to(*p1)
     if k>1.8 and plane is near:beads.append(p0)
    tint(c,glaze,.78*alpha);c.set_line_width(max(.56,.47*k));c.stroke()
    for tip in beads:oval(c,brass,*tip,.72*k)
  line(c,brass,max(.78,1.16*k),ridge)
  if k>.91:
   for i in (-1,1):
    line(c,cream,max(.68,.95*k),[P(x+i*w0,z,peak+edgeRise),P(x+i*(w0+2),z,peak+edgeRise+3)])
  line(c,black,max(.85,2.76*k),near)
  line(c,brass,max(.65,.98*k),near)
  if k>.6:
   for end in (0,-1):line(c,brass,max(.5,.68*k),[near[end],ridge[end]],.79)
 storey(w,d,bottom,H)
 if tower:storey(w*.74,d*.67,bottom+H+9,14,True)
