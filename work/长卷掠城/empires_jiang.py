"""The board opens above Jianghuai. A locator, never a campaign track, becomes the moon."""
from ink import *
from writing import letters
from terrain_data import mercator

# Wujiang in present-day He County, on the northern side of the lower Yangtze.
# The old ferry is not a surveyed point. Use the locality, not a historic river course.
# https://www.ahjjjc.gov.cn/z/106533/
# https://mapcarta.com/15928074
# The separate Honggou story belongs at Xingyang.
# https://mzj.zhengzhou.gov.cn/work/10026697.jhtml
X,Y0=mercator(118.46,31.86)
def local(lon,lat):
 x,y=mercator(lon,lat)
 return float(x-X),float(y-Y0)

@lru_cache(1)
def ground():
 from scipy.ndimage import gaussian_filter,zoom
 # An oblique raking light resolves the low ridges east of Chaohu.
 h=np.load(BASE/'relief.npz')['metres']
 x0=round(X)-812;y0=round(Y0)-592
 h=np.maximum(h[y0:y0+1030,x0:x0+1484].astype('f4'),0)
 h=gaussian_filter(h,.63)
 dy,dx=np.gradient(h);lap=gaussian_filter(h,2.8)-h
 mass=np.clip(np.log1p(h/23)*.315,0,1)
 relief=np.hypot(dx,dy)+abs(lap)
 slope=np.tanh((.84*dx+.69*dy-.36*lap)/18)
 shade=np.clip(.18+.32*mass+.52*slope*np.clip(.1+relief/37,0,1),0,1)
 z=zoom(h,1.6,order=1)
 shade=zoom(shade,1.6,order=1)
 contour=(1-np.minimum(1,np.abs((z/52+.5)%1-.5)*13))*(z>39)
 shade+=.19*contour
 levels=[0,.15,.255,.33,.42,.51,.65,.82,1]
 ramp=np.array([[5,16,22],[13,32,41],[24,61,63],[47,78,69],[77,100,78],
                [123,126,77],[163,134,67],[204,156,79],[241,203,121]])
 p=np.full((*shade.shape,4),255,'u1')
 for i in range(3):p[:,:,2-i]=np.interp(shade,levels,ramp[:,i])
 f=cairo.ImageSurface.create_for_data(p,cairo.FORMAT_ARGB32,p.shape[1],p.shape[0])
 return f,x0-X,y0-Y0

@lru_cache(1)
def rivers():
 from atlas import RIVERS
 from scipy.interpolate import PchipInterpolator
 out=[]
 for name in ('淮','江'):
  world=RIVERS[name]
  if name=='江':
   # Regional schematic; modern river engineering and reservoirs are excluded.
   world=world[:6]+[(118.382,31.603),(118.435,31.713),(118.47,31.753),
                    (118.532,31.80),(118.554,31.869),(118.63,31.98)]+world[8:]
  pts=np.array([local(*p) for p in world])
  dist=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]
  u=np.linspace(0,dist[-1],931)
  xy=PchipInterpolator(dist,pts)(u)
  xy[:,1]+=(np.sin(u*.165)*.8+np.cos(u*.68)*.47+np.cos(u*2.6)*.22)
  out.append(xy.tolist())
 return out

def frame(t):
 turn=S(t,91.80,92.44);dive=S(t,92.43,92.99)
 x=1198-288*turn-70*dive
 y=622-138*turn-173*dive
 a=-.15+.21*turn+.71*dive
 k=1.69+.58*turn+.41*S(t,92.1,92.71)+11*dive**2
 j=k*(.61+.31*turn-.52*dive)
 return x,y,a,k,j

def survey(c,t):
 x,y,a,k,j=frame(t)
 f,dx,dy=ground()
 with at(c,x,y,k,a,j):
  with at(c,dx,dy,1/1.6):
   c.set_source_surface(f)
   c.get_source().set_extend(cairo.EXTEND_PAD)
   c.paint()
  for m,pts in enumerate(rivers()):
   w=(3.9 if not m else 5.7)+m*4*S(t,92.56,92.9)
   for size,color,alpha in ((3.4,'07202a',.57),(1.53,'071516',1),(1.19,'76b6ad' if not m else 'd89d4b',1),(.75,'337c80' if not m else 'be5929',1),(.24,'a7d9cc' if not m else 'ffd776',.96)):
    line(c,color,w*size,pts,alpha)
   for i in range(3,917,8):
    xx,yy=pts[i]
    stroke(c,Y if m else 'b6d5c9',(xx,yy-4),(xx+4,yy-7),.86,0,.64)
  # Hatch clusters follow the local plate, never screen space.
  for i in range(132):
   xx=(i*79)%1119-611;yy=(i*223)%608-354
   for l in range(3):
    stroke(c,'dbba79',(xx+1.7*l,yy),(xx+1.7*l+4,yy-4),.66,0,.49)

def to_water(c,t,ford):
 x,y,a,k,j=frame(t)
 mark=S(t,92.06,92.29)
 dive=S(t,92.68,93.14)
 v=S(t,92.7,93.07)
 op=mark*(1-S(t,92.68,92.89))
 if op>.003:
  for n in range(2):
   c.arc(x,y,22+26*n+23*mark,0,TAU);tint(c,Y,(.78-.37*n)*op);c.set_line_width(2.2);c.stroke()
  letters(c,'乌江',x-124,y-52,76,'ffde8f',0,edge=6,op=op)
 if mark<.005:return
 r=15*mark+222*v
 for col,dr in [('81371d',9),('de4822',5),('ffe6a6',0)]:
  oval(c,col,x,y,r+dr,a=mark)
 if dive<=0:return
 # Keep the reveal tied to the projected river all the way to the far bank.
 # Along each screen column the water and sky displace the two shores.
 px,py=np.asarray(rivers()[1]).T
 xx=x+px*k*cos(a)-py*j*sin(a)
 yy=y+px*k*sin(a)+py*j*cos(a)
 order=np.argsort(xx)
 xin=np.arange(-24,1636,6)
 yin=np.interp(xin,xx[order],yy[order])
 upper=[];lower=[]
 for u,h in zip(xin,yin):
  delay=abs(u-x)/1024
  widen=S(t,92.684+delay*.067,93.05+.042*delay)
  rise=S(t,92.798+delay*.071,93.079+delay*.083)
  if not widen and not rise:h=min(920,h)
  bottom=h+(1032-h)*widen
  top=L(h,428,widen)-105*widen-532*rise
  # A single opening extends from the bend to the sky via the locating disc.
  if abs(u-x)<r and t>92.776:
   cap=y-sqrt(max(0,r*r-(u-x)**2))
   top=min(top,L(top,cap,S(t,92.776,92.849)))
  if bottom>top:
   upper.append((u,top));lower.append((u,bottom))
  else:
   upper.append((u,h));lower.append((u,h))
 if not upper:return
 c.save()
 path(c,upper+lower[::-1]);c.close_path();c.clip()
 ford(c,t)
 c.restore()
