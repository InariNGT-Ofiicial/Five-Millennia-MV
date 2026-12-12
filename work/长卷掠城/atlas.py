"""Two views of the same piece of eastern China. The terrain and routes have different provenances."""
from ink import *
from writing import *
from terrain_data import mercator
from scipy.ndimage import gaussian_filter,gaussian_filter1d
from scipy.interpolate import CubicSpline
# Web Mercator, same scale and land relief in both periods.
SCALE=.830
ORIGIN=np.array(mercator(115.88,33.54))
def geo(lon,lat):
 return (np.array(mercator(lon,lat))-ORIGIN)*SCALE+np.array([800,450])
# Control points in longitude, latitude. These are narrative alignments at regional scale.
JIN=(112.62,34.74)
SUI=(112.46,34.674)
JIANGDU=(119.43,32.4)
LUOKOU=(113.075,34.847)
BANZHU=(113.235,34.897)
HUAI=(118.504,33.022)
SHANYANG=(119.137,33.515)
RIVERS={
 '河':[(109.36,36.5),(110.62,35.34),(110.38,34.62),(110.72,34.59),(111.18,34.809),(111.83,34.961),(112.32,34.876),(112.6,34.866),LUOKOU,BANZHU,(113.69,34.963),(114.04,35.085),(114.40,35.37),(114.55,35.57),(114.87,35.79),(115.11,35.95),(115.67,36.09),(116.32,36.44)],
 '洛':[(110.86,33.77),(111.32,34.034),(111.66,34.35),(112.16,34.50),SUI,(112.68,34.695),(112.91,34.735),LUOKOU],
 '淮':[(113.35,32.49),(113.95,32.37),(114.45,32.39),(114.77,32.39),(115.36,32.48),(115.64,32.45),(116.11,32.69),(116.47,32.565),(116.93,32.67),(117.19,32.96),(117.39,32.96),(117.59,33.13),(117.91,32.95),(118.23,33.05),HUAI,(118.75,33.24),(119.01,33.44),SHANYANG,(119.42,33.655),(119.99,34.038),(120.45,34.26),(121.5,34.51)],
 '江':[(115,29.78),(116.3,29.7),(117.15,30.46),(117.546,30.65),(117.824,30.91),(118.33,31.39),(118.4,31.68),(118.63,31.98),(118.737,32.09),(118.985,32.177),(119.21,32.248),(119.427,32.253),(119.735,32.343),(120.11,31.99),(120.65,31.964),(121.038,31.86),(121.9,31.539)]}
ROUTE=[SUI,(112.69,34.691),(112.915,34.731),LUOKOU,BANZHU,(113.40,34.834),(113.716,34.792),(113.976,34.761),(114.331,34.792),(114.77,34.575),(115.077,34.44),(115.31,34.41),(115.64,34.388),(116.109,34.225),(116.414,33.945),(116.686,33.80),(116.98,33.655),(117.33,33.556),(117.56,33.55),(117.88,33.482),(118.191,33.404),HUAI,(118.75,33.24),(119.01,33.44),SHANYANG,(119.18,33.205),(119.31,33.02),(119.423,32.795),(119.508,32.56),JIANGDU]
def spline(points,n=660):
 p=np.array([geo(*x) for x in points])
 d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
 return CubicSpline(d,p,bc_type='natural')(np.linspace(0,d[-1],n))
def winding(points,seed,rough=1.8):
 rng=np.random.default_rng(491+seed)
 delta=np.zeros_like(points)
 for w,amp in [(8,1.56),(2.3,.81),(.7,.42)]:
  v=gaussian_filter1d(rng.normal(size=delta.shape),w,axis=0)
  delta+=v*amp/v.std()
 return points+delta*rough*np.sin(np.linspace(0,np.pi,len(points)))[:,None]**.35
WATER=[winding(spline(points),j,[2.1,.82,1.9,1.9][j]) for j,points in enumerate(RIVERS.values())]
GOLD=spline(ROUTE,700)
def terrain():
 cached=TMP/'relief-etch.npy'
 if cached.exists():
  pix=np.load(cached);return cairo.ImageSurface.create_for_data(pix,cairo.FORMAT_ARGB32,pix.shape[1],pix.shape[0])
 dem=np.load(BASE/'relief.npz')['metres'].astype('f4')
 # Omit the modern coastline and reservoirs. Ancient waterways are drawn independently.
 terrain=gaussian_filter(np.maximum(0,dem),.69)
 z=terrain
 dzdy,dzdx=np.gradient(z)
 lap=gaussian_filter(z,4)-gaussian_filter(z,.91)
 slope=np.hypot(dzdx,dzdy)
 height=np.minimum(1,np.log1p(z/122.)*.407)
 lit=.5+.5*np.tanh((dzdx*.8+dzdy*.7-lap*.4)/37.)
 ridge=np.clip((slope+np.abs(lap))*.021,0,1)
 # Large shadows give the west mass; pale ochre catches the east-facing ridges.
 toner=np.clip(.21+.15*height+(lit-.44)*ridge*.60+.06*np.sin(np.log1p(z)*2.4),0,1)
 bands=[0,.19,.295,.4,.59,.81,.97]
 pigments=np.array([[5,17,27],[9,37,44],[26,68,68],[46,90,80],[93,126,96],[197,163,90],[255,216,139]])
 rgb=np.stack([np.interp(toner,bands,v) for v in pigments.T],2).astype('f4')
 rng=np.random.default_rng(897)
 grain=gaussian_filter(rng.normal(size=z.shape).astype('f4'),(.64,2.1))*7
 contours=(np.maximum(0,1-np.abs((z/115+.5)%1-.5)*15))*(z>94)
 rgb*=np.maximum(.39,1.+(grain*.026+contours*.3))[:,:,None]
 pix=np.empty((*z.shape,4),'u1');pix[:,:,:3]=np.clip(rgb[:,:,::-1],0,255).astype('u1');pix[:,:,3]=255
 np.save(cached,pix)
 return cairo.ImageSurface.create_for_data(pix,cairo.FORMAT_ARGB32,z.shape[1],z.shape[0])
@lru_cache(2)
def plate():
 dem=terrain();f=cairo.ImageSurface(cairo.FORMAT_ARGB32,2360,1455);c=cairo.Context(f)
 c.scale(1.25,1.25);c.translate(136,126)
 x,y=np.array([800,450])-ORIGIN*SCALE
 with at(c,x,y,SCALE):
  c.set_source_surface(dem);c.paint()
 # The major flowing waters are cut into the plate like engraved lines.
 for j,p in enumerate(WATER):
  w=[6,3,5,8][j]
  pts=p.tolist()
  for col,l,op in [('0c2428',w+11,.63),('113742',w+3,1),('c79951' if j==0 else '64acac',w,.97),('efcf88' if j==0 else 'c2e0c4',w*.31,.86)]:
   line(c,col,l,pts,op)
  line(c,'b6c39b',.95,(p+[0,w*.95]).tolist(),.77)
  line(c,'ffcf72' if j==0 else '92c3ae',.84,(p-[0,w]).tolist(),.71)
 # Fine etched hachures, pine clusters. They resolve the flat land of the plain.
 rng=random.Random(47)
 for i in range(1371):
  x=rng.uniform(-130,1720);y=rng.uniform(-120,1010)
  if i%3:
   for k in range(3):stroke(c,'a4bea0',(x+k*2,y),(x+5+k*2,y-2),.75,0,.29)
  else:
   stroke(c,Y,(x,y),(x+11,y),1.1,0,.42)
 # Seaward margin intentionally disappears in mist; no contemporary coastline.
 a=cairo.LinearGradient(1370,0,1650,0)
 a.add_color_stop_rgba(0,.04,.09,.11,0);a.add_color_stop_rgba(1,.045,.11,.129,.9);box(c,a,1370,-123,400,1140)
 return f
def base(c):
 with at(c,-136,-126,.8):
  c.set_source_surface(plate());c.paint()
def nimbus(c,x,y,r,op=.61,warm=False):
 g=cairo.RadialGradient(x,y,1,x,y,r)
 col= (1.,.54,.13) if warm else (.014,.043,.063)
 for t,k in [(0,1),(.51,.61),(1,0)]:g.add_color_stop_rgba(t,*col,op*k)
 box(c,g,x-r,y-r,r*2,r*2)
def caption(c,s,x,y,z,angle=0,col='bee3d4',opacity=1):
 nimbus(c,x,y,z*(1.2+.51*len(s)),.66*opacity)
 letters(c,s,x,y,z,col,font=2,space=1.22,angle=angle,op=opacity,edge=3)
def town(c,coords,name,offx,offy,n,scale=1,active=1):
 x,y=geo(*coords)
 with at(c,x,y,scale):
  nimbus(c,0,0,82,.57*active,True)
  r=(n%31)/31
  c.arc(0,0,16+r*29,0,TAU);tint(c,Y,(1-r)*.7*active);c.set_line_width(1.9);c.stroke()
  poly(c,D,[(-18,0),(0,-18),(18,0),(0,18)])
  line(c,Y,2.3,[(-18,0),(0,-18),(18,0),(0,18),(-18,0)])
  oval(c,'9c2516',0,0,11);oval(c,W,0,0,5.7)
 nimbus(c,x+offx,y+offy,88,.87)
 letters(c,name,x+offx,y+offy,61,'ffe7af' if active>.42 else '9ea994',0,edge=4.6)
def glowingline(c,p,w=7,op=1):
 if len(p)<2:return
 pts=p.tolist()
 for m,col,a in [(5.6,'ed5a17',.15),(2.85,'fa8e27',.31),(1.4,'ff921d',.9),(.91,'ffe48b',1),(.37,'fff7cc',1)]:
  line(c,col,w*m,pts,op*a)
def legend(c,n,channel):
 caption(c,'黄河',488,105,41,-.23,'f4cb81')
 caption(c,'淮水',965,523,41,-.15,opacity=S(n,178,181) if channel else 1)
 caption(c,'长江',1111,680,42,-.37,opacity=S(n,181,184) if channel else 1)
 town(c,SUI if channel else JIN,'洛阳',-17,-66,n)
 if not channel:
  caption(c,'江南',1314,742,42,0,'fae2aa')
 if channel:
  if n>180:
   c.push_group()
   town(c,JIANGDU,'江都',94,-19,n,.92,.58+.42*S(n,194,205))
   c.pop_group_to_source();c.paint_with_alpha(S(n,180,183))
  caption(c,'通济渠',855,244,52,.28,'ffeeae',S(n,179,182))
  letters(c,'邗沟',1420,510,46,'ffde98',2,vertical=True,edge=3,op=S(n,181,191))
def waterway(c,n,read_at=None):
 base(c)
 u=S(n,175,205)
 m=int(699*(.54*u+.46*lin(n,175,205)))+1
 line(c,'e9af4e',2.4,GOLD.tolist(),.55)
 glowingline(c,GOLD[:m],8)
 x,y=GOLD[m-1];nimbus(c,x,y,121,.83,True)
 for i in range(90):
  j=int(m-1-i*.66)
  if j<0:break
  dx=sin(i*72+n*.21)*i*.368;dy=cos(i*111+n*.32)*i*.31
  xx,yy=GOLD[j];oval(c,W,xx+dx,yy+dy,2.3-i/50,a=.92-i*.008)
 oval(c,W,x,y,8)
 fade=1-S(n,205,211)
 if read_at is not None:fade*=S(read_at,175,178)
 if fade>.01:
  c.push_group();legend(c,n if read_at is None else read_at,True);c.pop_group_to_source();c.paint_with_alpha(fade)
def march(c,n):
 base(c)
 # These are directional flows, not a track of a particular family's migration.
 routes=[[(112.58,34.74),(113.72,34.28),(114.6,33.71),(115.4,32.84),(116.21,32.53),(117.23,31.9),(118.2,31.38),(118.53,31.04)],[(115.15,35.74),(115.47,34.68),(116.45,33.92),(117.37,32.86),(118.53,32.34),(118.855,31.88)],[(118.2,35.91),(118.32,34.6),(118.92,33.65),(119.19,33.25),(119.46,32.24),(119.63,31.78)]]
 for j,route in enumerate(routes):
  p=spline(route,251)
  k=min(251,int(251*S(n,39+4*j,79+4*j)))
  pts=p[:k]
  if len(pts)<2:continue
  line(c,'0c282e',8,pts.tolist(),.55)
  line(c,'df8041',4.3,pts.tolist(),.91)
  for i in range(177):
   ii=int((2.83*n+i*18.31+j*75)%251)
   if ii>=k:continue
   x,y=pts[ii];dx=sin(23*i)*14*cos(i)
   stroke(c,W if i%5 else A,(x+dx,y),(x+dx-3,y-8),5.65,.21,.93)
  x,y=pts[-1];nimbus(c,x,y,56,.26,True)
 legend(c,n,False)
def chart(c,n):
 if n<148:march(c,n)
 else:waterway(c,n)
if __name__=='__main__':
 for q in (82,208):
  f,c=surface(1440,810);chart(c,q);f.write_to_png(str(TMP/f'map{q}.png'))
 print('Coordinates',geo(*JIN),geo(*SUI),geo(*JIANGDU))
