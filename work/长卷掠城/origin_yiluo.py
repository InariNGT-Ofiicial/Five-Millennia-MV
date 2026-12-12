"""A fire in the Yiluo basin. Distances are km around the Erlitou terrace, looking south.
Archaeological anchors, indicative roofs, field boundaries and channel meanders:
https://www.ecsponline.com/yz/B3E12468862CC4CA4A835C2D1D6AE56EB000.pdf#page=18
https://www.cssn.cn/skgz/bwyc/202501/t20250110_5833035.shtml
https://www.nopss.gov.cn/n1/2021/0208/c219544-32025885.html
"""
from ink import *
from terrain_data import mercator
from origin_dawn import halo,flame,glint
from writing import letters
REF=np.array(mercator(112.684,34.696))
KM=.503
def basin(lon,lat):
 return tuple((REF-mercator(lon,lat))*KM)

@lru_cache(1)
def mantle():
 from scipy.ndimage import gaussian_filter,map_coordinates
 h=np.load(BASE/'relief.npz')['metres'].astype('f4')
 n=2000;p=8
 q=(np.arange(n,dtype='f4')-n//2)/(KM*p)
 # Actual DEM elevations; foreshorten the surface from north to south. Sum visible ridges.
 a=map_coordinates(h,np.array(np.broadcast_arrays(REF[1]-q[:,None],REF[0]-q[None,:])),order=3)
 a=gaussian_filter(a,1.1)
 dy,dx=np.gradient(a)
 light=np.tanh((.65*dx-.91*dy)/18)
 level=np.clip((a-114)/550,0,1)
 slope=np.minimum(1,np.hypot(dy,dx)/17)
 value=.235+level*.086+slope*(.343*light+.091)
 value+=.042*np.cos(a*.031)+.054*np.cos(a*.108)
 value+=.19*np.maximum(0,1-abs((a/115+.5)%1-.5)*12)*level
 value+=gaussian_filter(np.random.default_rng(106).normal(0,.14,a.shape).astype('f4'),(.57,1.7))
 height=np.maximum(0,a-116)*(.0066*p)
 rows=np.arange(n,dtype='f4')
 for i in range(n):
  profile=rows-height[:,i]
  back=np.minimum.accumulate(profile[::-1])[::-1]
  value[:,i]=np.interp(rows,back,value[:,i])
 px=np.full((n,n,4),255,'u1')
 colors=np.array([[6,19,30],[15,39,44],[31,62,56],[68,82,59],[126,109,61],[181,141,66],[241,191,105],[255,230,166]])
 for i in range(3):px[:,:,2-i]=np.interp(value,[0,.135,.24,.31,.41,.55,.74,.94],colors[:,i])
 return cairo.ImageSurface.create_for_data(px,cairo.FORMAT_ARGB32,n,n)

# Use the palaeogeographic hypothesis of the Luo joining the Yi west of the site.
# This is a regional illustration. No modern reservoir or later northern canal.
@lru_cache(1)
def streambeds():
 from scipy.interpolate import CubicSpline
 joint=(112.604,34.661);mouth=(113.071,34.842)
 routes=[[(111.595,34.327),(112.093,34.459),(112.212,34.537),(112.304,34.558),(112.41,34.635),(112.48,34.651),(112.526,34.664),joint],
 [(111.761,33.776),(112.162,34.219),(112.375,34.411),(112.459,34.523),(112.478,34.575),(112.512,34.604),(112.567,34.626),joint],
 [joint,(112.646,34.671),(112.674,34.677),(112.7,34.679),(112.729,34.683),(112.783,34.696),(112.82,34.717),(112.921,34.752),(113.0,34.785),mouth],
 [(111.47,34.852),(111.85,34.95),(112.181,34.895),(112.426,34.87),(112.621,34.86),(112.859,34.837),mouth,(113.274,34.902),(113.46,34.92),(113.764,34.975)]]
 beds=[]
 for route in routes:
  points=np.asarray([basin(*p) for p in route])
  d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(points,axis=0),axis=1))]
  u=np.linspace(0,d[-1],540)
  xy=CubicSpline(d,points,bc_type='natural')(u)
  xy[:,1]+=(np.sin(1.35*u)*.31+np.sin(3.7*u)*.11+np.sin(9.2*u)*.064)*np.sin(pi*u/d[-1])**.5
  beds.append(xy.tolist())
 return beds

def river(c,t,s):
 for col,weight,a in [('132a30',3.94,.67),('8d7547',2.03,.88),('d8b06a',1.6,.92),('53a69a',1.23,1),('ddffd8',.36,1)]:
  for j,path in enumerate(streambeds()):
   w=[.125,.095,.18,.44][j]+3.7/s
   color={'53a69a':'c56029','ddffd8':'ffdd75'}.get(col,col) if j==3 else col
   line(c,color,w*weight,path,a)
 for j,path in enumerate(streambeds()):
  w=[.125,.095,.18,.44][j]+3.7/s
  for i in range(1,520,9):
   x,y=path[i]
   stroke(c,'fff2ae',(x,y-w*.43),(x+.22,y-w*.35),.89/s,1,.87)
 for i,j in [(0,1),(2,3)]:
  x,y=streambeds()[i][-1]
  oval(c,'ddffd8' if i==0 else 'ffd776',x,y,.08+1.23/s)

@lru_cache(1)
def cropland():
 rng=random.Random(89);tiles=[]
 for i in range(-16,17):
  for j in range(-6,21):
   x=i*.323+.033*rng.random()+.14*sin(j*.53)
   y=j*.19+.014*rng.random()+.18*sin(i*.4+j*.17)
   if -1.02<x<.82 and -.99<y<.74:continue
   if abs(x)>.9+6*rng.random() or y>1.16+3*rng.random() or rng.random()<.16:continue
   tiles.append((x,y,.25+rng.random()*.063,.139+.034*rng.random(),rng.choice(('774321','955928','525736','a37334','795528','aa743a'))))
 return tiles

def roof(c,x,y,w,z,sk,s,lit=False):
 # Eaves, timber walk, and lit doorway. Roof and base shift separately as the eye rises.
 h=min(.011,w*.31)*sk
 box(c,'432b22',x-w*.52,y-z*.5,w*1.04,z)
 poly(c,'32191b',[(x-w*.52,y),(x+w*.52,y),(x+w*.63,y+z*.68),(x-w*.27,y+z*.66)],.51)
 box(c,'a25d30',x-w*.5,y+z*.5-h*.5,w,h*.5)
 if s*w>13:
  box(c,'ffbe55' if lit else '381f1b',x-w*.14,y+z*.5-h*.41,w*.24,h*.41)
  for j in range(6):
   q=x+w*(j/5-.493);line(c,'5d2d22',w*.016,[(q,y+z*.49),(q,y+z*.5-h*.6)])
 top=y-h
 for k in (-1,1):
  eave=y+k*z*.54-h*.48
  p=[(x-w*.56,eave),(x-w*.32,top),(x+w*.32,top),(x+w*.56,eave)]
  poly(c,'d39349' if k==1 else '603623',p);line(c,'ffbf5e',min(.06*w,1.35/s),p[:3])
  if s*w>25:
   for i in range(-7,8):
    xx=x+w*i*.077
    stroke(c,'67301c' if i%2 else 'a36c36',(xx,eave),(x+w*i*.042,top),w*.031,.74)

def town(c,t,s,sk):
 pad=1100/s
 box(c,'93602c',-.871,-.956,1.726,1.671)
 for i in range(-4,5):
  x=.19*i
  if abs(x)>pad+.16:continue
  for j in range(-5,4):
   y=.164*j
   if abs(y)>2*pad+.14:continue
   seed=17*i+119*j
   col=('84522c','674927','6c4f28','995831','5b4124')[(i*j+seed)%5]
   box(c,col,x-.087,y-.076,.174,.152)
   if abs(i)+abs(j)>3 and (seed+i*j)%7==0:continue
   if abs(i)<1.5 and j in (-1,-2):continue
   for n in range(9):
    xx=x+.049*(n%3-1)+.013*cos(n+seed*31)
    yy=y+.043*(n//3-1)+.012*sin(seed*7+n)
    if i==j==0 and abs(yy)<.037 and abs(xx)<.036:continue
    if abs(xx)>pad+.03 or abs(yy)>2*pad+.04:continue
    if (n+seed)%4==1:
     oval(c,'694321',xx,yy,.013,.017)
     oval(c,'435429',xx-.004,yy-.007,.009,.013)
     continue
    if s>146:roof(c,xx,yy,.025+.011*sin(n*11+seed),.014+.004*cos(seed),sk,s,n%2)
    else:box(c,'e4a34d' if n%2 else '432719',xx-.016,yy-.012,.031,.025)
   if i or j:oval(c,'ffcb6b',x,y,max(.003,1.9/s))
 # Central rammed-earth compound, with broad roads and parallel courtyards north of the workshop.
 if pad>.054:
  box(c,'e1a451',-.188,-.409,.376,.326)
  box(c,'9c6132',-.179,-.4,.358,.308)
  for x in (-.087,.087):
   for y in (-.316,-.174):
    box(c,'562e1b',x-.076,y-.065,.152,.13)
    box(c,'a96a34',x-.067,y-.056,.134,.112)
    roof(c,x,y-.034,.11,.044,sk,s,True)
    roof(c,x,y+.043,.064,.023,sk,s)
 if s>324:
  for k in (-1,1):
   for j in range(-5,6):
    x=k*.019;y=.011*j
    if j in (3,-4) or j==2*k:continue
    roof(c,x,y,.014+.002*cos(26*j),.008,sk,s,j%3)
    if s>4510:
     box(c,'35251d',k*.01,y-.005,.001,.012)
     for i in range(4):oval(c,'edb76b',k*.01,y-.005+i*.003,.00031)
  for j in range(16):
   a=j*pi/8;x=.0048*cos(a);y=.0048*sin(a)
   poly(c,'4d2d22',[(x-.0012,y),(x,y-.0014),(x+.0018,y+.0004),(x,y+.0013)])
   stroke(c,'ce9044',(x-.0008,y),(x+.0001,y-.0011),.00019)
  if s>8500:
   for i in range(42):
    a=i*4.77;d=.006+.006*abs(sin(i*46));x=d*cos(a);y=d*sin(a)
    oval(c,'533321',x,y,.00035,.00042)
    if i%3:stroke(c,'d59750',(x-.00024,y-.00013),(x+.00025,y),.0001)

def ascend(c,t,loom,citadel):
 # The round jewel at row 8, column 12 is exactly (825,425) on the loom.
 if t>=34.355:
  citadel(c,t)
  return
 op=S(t,30.97,31.43)
 r=lin(t,30.85,33.21)
 s=12.6*exp(8.63*(1-(.7*S(r)+.3*r)))
 f=S(t,31.1,33.6)
 tilt=.49+.174*f
 roll=.11*sin(f*pi*2)-.057*f
 x=825+83*sin(pi*f)-137*f;y=425+48*f
 exit=S(t,33.61,34.31)
 # Same bead as the central strand of the crown, row four in finial().
 u=S(t,34.29,36.41)
 b=.11*sin(t*4);factor=1.72-.65*u
 dx=-73*sin(b);dy=-56+73*cos(b)
 tx=790+factor*(dx*cos(.05)+dy*sin(.05));ty=461+75*u+factor*(dy*cos(.05)-dx*sin(.05))
 x=L(x,tx,exit);y=L(y,ty,exit)
 sk=sqrt(1-tilt*tilt)/tilt
 with at(c,x,y,s,roll,s*tilt):
  # At courtyard height the image is wholly filled by the foreground earthwork.
  if s<2200:
   with at(c,-125,-125,1/8):
    c.set_source_surface(mantle());c.get_source().set_extend(cairo.EXTEND_PAD);c.paint()
  else:box(c,'674426',-4,-4,8,8)
  if s<1870:
   for xx,yy,w,h,color in cropland():
    if abs(xx)*s>1200 or abs(yy)*s>1850:continue
    a=.072*sin(2*xx+2*yy)
    poly(c,color,[(xx,yy),(xx+w,yy+a),(xx+w-.031,yy+h+a),(xx-.013,yy+h-.011)],.83)
    if s>49:
     for i in range(5):
      offset=.042*i+.014
      stroke(c,Y,(xx+offset,yy+a*offset/w),(xx+offset-.016,yy+h+a*offset/w),.004,.94,.57)
  if s<799:river(c,t,s)
  town(c,t,s,sk)
 # Hearth sparks remain attached to the workshop as the basin opens out.
 size=max(7,s*.0035)
 halo(c,x,y,size*2.74+73,'ffba46',.79)
 if s>392:
  oval(c,'401d17',x,y,size*1.06,size*.56)
  oval(c,'e86221',x,y,size*.86,size*.48)
  for k in range(-2,3):flame(c,x+k*size*.28,y+size*.19,size*.0057*(1-.24*abs(k)),t,k)
 for j in range(63):
  p=(j*.71+t*1.05)%1
  xx=x+(41+size)*(sin(51*j)+.23*cos(4*t))*p
  yy=y-p*(71+size*3)*(.71+.29*cos(41*j))
  stroke(c,W,(xx,yy),(xx+3,yy+4+7*p),2.21,.12,.83*(1-p))
 if t<31.51:
  c.save();c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);c.rectangle(-10,-10,1620,920)
  d=max(.001,op*(.19+.81*op)*1881)
  c.move_to(x-d,y);c.line_to(x,y-d*.724);c.line_to(x+d,y);c.line_to(x,y+d*.724);c.close_path();c.clip()
  with at(c,x,y,1.37+.48*op):
   c.translate(-825,-425);loom(c,t)
  c.restore()
  line(c,'ffde78',6,[(x-d,y),(x,y-d*.724),(x+d,y),(x,y+d*.724),(x-d,y)],1-op)
  halo(c,x,y,167,'ff9926',.79*(1-op))
 show=S(t,32.34,32.83)*(1-S(t,33.68,34.06))
 if show>.001:
  letters(c,'二里头遗址',x-18,y+67,53,'ffdf98',0,space=1.07,op=show,edge=5)
  for name,lon,lat,d1,d2 in [('嵩山',112.953,34.487,0,-76),('洛水',112.285,34.551,38,-45),('伊水',112.45,34.512,-74,28)]:
   dx,dy=basin(lon,lat);a=x+s*(dx*cos(roll)-dy*tilt*sin(roll))+d1;b=y+s*(dx*sin(roll)+dy*tilt*cos(roll))+d2
   ink=show*S(a,204,286)*(1-S(a,1240,1339))*S(b,60,133)
   if ink>.001:letters(c,name,a,b,44,'fae5ad',2,space=1.12,edge=5,op=ink)
 if exit>.001:
  # Night comes from the periphery. The last coal splits into reflected beads.
  box(c,'0a1620',0,0,1600,900,.72*exit)
  for j in range(71):
   ph=j*2.41+.42*t
   l=(1-exit)*738*(.2+.8*abs(cos(71*j)))
   a=x+l*cos(ph);b=y+.73*l*sin(ph)
   stroke(c,Y,(a,b),(a+22*cos(ph),b+16*sin(ph)),4,0,exit)
  if t>34.02:
   v=S(t,34.02,34.399)
   def burn(j):
    a=j*TAU/198;r=1420*v**1.63
    s=1+.096*sin(7*a+5*t)+.05*cos(26*a-9*t)+.044*cos(55*a)
    return x+s*r*cos(a),y+.84*r*s*sin(a)
   rim=[burn(k) for k in range(199)]
   c.save();path(c,rim);c.close_path();c.clip()
   citadel(c,t);c.restore()
   for col,w in [('972919',27),('d25220',13),('ffd27c',4)]:
    line(c,col,w,rim)
   for n in range(0,198,2):
    px,py=rim[n]
    stroke(c,Y,(px,py),(px+12*sin(n),py-38*abs(cos(n))),1.2+n%6)
  halo(c,x,y,93+183*exit,'ff9d2e',.66*(1-S(t,34.19,34.4)))
  glint(c,x,y,max(.002,201*exit*(1-S(t,34.18,34.413))))
