"""Original flying-white lettering. Each cut travels along both edges of the brush."""
from brush_paths import *
from writing import rub,letters
from refrain import goldleaf,glint

def colour(kind,k):
 return {'hair':('fff2b6' if k%3==0 else 'ffbd42',.89),
  'split':('28130e',.86),'dry':('952e09',.58),'silk':('fff5b7' if k%4 else 'cc6d10',.66)}[kind]

def write_stroke(c,i,j,q,layer,n):
 segments=cuts(i,j)
 body=visible(segments[0][1],q)
 if not body:return
 if layer==0:
  with at(c,1,9):
   poly(c,'100e0c',body,.96)
   line(c,'100e0c',8,body,.82)
  with at(c,0,4):poly(c,'963311',body,.94)
  return
 ink=grad(723,173,762,684,'ffab27',(.21,'ffea98'),(.43,'ffedb6'),(.65,'eb9424'),(.85,'ffdf77'),'fff4b4')
 poly(c,ink,body)
 for k,(kind,section) in enumerate(segments[1:]):
  points=visible(section,q)
  if not points:continue
  col,op=colour(kind,k)
  poly(c,col,points,op)
 brushed_gold(c,body,q,n,i,j)
 if q<1:
  a,b=rails(i,j)[1][round(q*104)]
  x,y=(a+b)/2
  radius=min(65,11+hypot(*(b-a))*.5)
  if radius>13:glint(c,x,y,radius*.82,'ffdb74')

def put(c,t,i,layer):
 n=t*30
 if n<=LINES[i][0][0]:return
 cx,cy=CENTRES[i]
 wind=1-S(n,LINES[i][0][0],(57,58,59,60,62)[i])
 burst=bell(n-58.1,1.65)
 fold=S(n,89.1,94.31)
 pull=1-.068*S(n,56,67)+.048*S(n,69,88)
 with at(c,cx+(cx-795)*.044*(pull-1)+wind*(cx-800)*.18+(i-2)*206*fold,
         cy+(161 if i%2 else -119)*wind-46*fold,
         pull*(1+.26*wind+.043*burst+.50*fold),-.115*wind+.041*(i-2)*fold):
  sx,sy,theta,x,y=POSE[i]
  c.translate(x+(800-cx)*.041*(1-S(n,58,67)),y);c.rotate(theta);c.scale(sx,sy)
  c.translate(-cx,-cy)
  for j,(a,b,_) in enumerate(LINES[i]):
   q=lin(n,a,b)
   if q>0:write_stroke(c,i,j,.5*q+.5*S(q),layer,n)

def autograph(c,n):
 # A small red artist's seal beside the last descending stroke.
 a=S(n,67.6,70.15)*(1-S(n,87,90.6))
 if not a:return
 with at(c,1481,607,1+.45*(1-a)-.061*bell(n-70.2,.76),.061):
  c.push_group()
  rub(c,-34,-89,68,178,'b52712',1,17)
  line(c,'ffbc65',1.7,[(-29,-84),(29,-84),(29,84),(-29,84),(-29,-84)])
  letters(c,'小少焱',0,0,55,'ffecb2',1,space=.96,vertical=True)
  c.pop_group_to_source();c.paint_with_alpha(a)

def brush_wind(c,n):
 # The golden whisker extends into a brush tip that grazes the bottoms of the characters.
 u=lin(n,46.1,57.8);end=lin(n,51.7,63.4)
 if end>=1 or u<=0:return
 def point(v):
  return -185+2030*v,572+97*sin(v*4.15)-43*cos(v*6.6)-74*(v-.5)
 r=random.Random(614)
 for j in range(43):
  a=r.uniform(-27,28);b=r.uniform(-14,24)
  pts=[]
  for m in range(33):
   k=m/32;v=L(end,u,k);x,y=point(v)
   pts.append((x,y+sin(7*v)*a+b*(1-k)))
  line(c,('cf3813','f39b27','ffdd76','fff4bc')[j%4],r.uniform(1,4.9),pts,(.32+.56*(1-u))*(1-end))
 for m in range(93):
  q=u-r.random()*.36
  if q<0:continue
  x,y=point(q);d=(u-q)*3
  yy=y+r.uniform(-112,127)*d
  stroke(c,('ed6116','ffcf56','fff8ca')[m%3],(x,yy),(x-r.uniform(2,55),yy+r.uniform(-16,22)),r.uniform(1,9),0,(1-end)*(1-d*.82))
 if u<1:glint(c,*point(u),119,'ffffcd')
def seam(t):
 a=S(t,2.685,2.946)
 return [(808+(.4+a)*(-25*cos(j*7)+15*sin(11*j)), -42+54*j) for j in range(20)]
def chisel(c,t):
 n=30*t
 if n<46:return
 dim=S(n,46,56)
 with at(c):
  c.push_group()
  band=cairo.LinearGradient(0,197,0,903)
  for frac,strength in [(0,0),(.24,.38),(.72,.53),(1,.11)]:band.add_color_stop_rgba(frac,.018,.03,.05,strength)
  box(c,band,-126,175,2000,921)
  for i in range(4):
   with at(c,787,492,1,-.07,.275+.049*i):
    shade=cairo.RadialGradient(0,0,490,0,0,985)
    shade.add_color_stop_rgba(0,.028,.033,.047,.29);shade.add_color_stop_rgba(1,.035,.035,.04,0)
    box(c,shade,-996,-996,2012,2012)
  c.pop_group_to_source();c.paint_with_alpha(dim)
 # Expanding crest and fragments are behind the inscription.
 u=lin(n,54,71);a=1-S(n,58,69)
 if 0<u<1:
  for j in range(3):
   with at(c,798,459,1,-.079,.54):
    c.arc(0,0,(1270-54*j)*u**.78,0,TAU)
    tint(c,('f95613','ffcc59','ffe2a2')[j],a*(.71-.09*j))
    c.set_line_width((27,6,2)[j]*(1-u)+.1);c.stroke()
 goldleaf(c,n,55,399,1.37,50)
 brush_wind(c,n)
 if n>53:
  r=random.Random(94)
  for j in range(125):
   theta=r.uniform(-pi,pi);s=r.uniform(377,1650)
   d=(n-54)*.08
   if d<0:continue
   x=800+cos(theta)*(91+s*d);y=451+sin(theta)*(53+s*.48*d)
   stroke(c,'ffe78f' if j%3 else 'eb7227',(x,y),(x-217*cos(theta),y-92*sin(theta)),1.3+j%6,0,.85*(1-S(n,57,67)))
 if n<94.4:
  c.push_group()
  for i in (0,1,3,4,2):
   for layer in [0,1]:put(c,t,i,layer)
  art=c.pop_group()
  dist=295*S(n,88,95.6)
  for k in (-1,1):
   with at(c,k*dist,0):
    path(c,seam(t)+[(805+k*1350,1100),(805+k*1350,-90)])
    c.close_path();c.clip();c.set_source(art);c.paint_with_alpha(1-S(n,90,94.5))
 autograph(c,n)
 if 64<n<88:
  # Light catches only three prominent bends of the wet gold.
  for x,y,f in [(207,359,65.8),(823,536,71.8),(1380,399,81.8)]:
   r=bell(n-f,1.5)
   if r>.01:glint(c,x,y,105*r,'fff5be')

@lru_cache(None)
def flecks_from_brush(i,j):
 # Ejected gold follows the last load-bearing section of each crossbar.
 _,pair=rails(i,j)
 pivot=pair.mean(1)
 rng=random.Random(4965+77*i+j)
 marks=[]
 for k in range(25):
  ix=rng.randint(76,99)
  dx,dy=pivot[ix]-pivot[ix-9]
  length=hypot(dx,dy)
  if length<2:continue
  dx/=length;dy/=length
  side=rng.choice([-1,1])
  f=rng.uniform(-11,67)
  spread=side*rng.uniform(7,61)
  x,y=pair[ix,0 if side<0 else 1]
  x+=f*dx+spread*dy
  y+=f*dy-spread*dx
  size=rng.uniform(.24,1.2)**3*2.5
  marks.append((x,y,dx,dy,size))
 return marks

def brushed_gold(c,body,q,n,i,j):
 # A sliver of light travels across the inscription with the second beat.
 if 62<n<85:
  sweep=-230+104*(n-62)
  with at(c):
   path(c,body);c.close_path();c.clip()
   for w,a in [(144,.16),(33,.34),(6,.39)]:
    poly(c,'fffada',[(sweep-w,55),(sweep+w,55),(sweep-251+w,840),(sweep-251-w,840)],a)
 if (i,j) not in ((0,2),(1,1),(2,0),(2,3),(3,2),(4,4)) or q<=.64:return
 for k,(x,y,dx,dy,r) in enumerate(flecks_from_brush(i,j)):
  u=S(q,.64+.035*(k%7),1)
  d=42*(1-u)
  col='ffda72' if k%3 else 'ffb241'
  if r>.045 and u>.05:
   px=x-d*dx;py=y-d*dy
   with at(c,px,py,r,atan2(dy,dx)):
    oval(c,col,0,0,1.17+.3*(k%5),.75,a=.87*u)
    stroke(c,col,(0,0),(5*(k%3+1),0),.77,.11,.74*u)

def title_svg(target):
 # Vector artwork taken at the same exposure as the poster. Each brush stroke
 # remains in its own group, including the dry edges, foiling and hairlines.
 data=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 96 1600 746" width="1600" height="746">',
  '<title>上下五千年 · 飞白分笔稿</title>',
  '<defs><linearGradient id="foil" gradientUnits="userSpaceOnUse" x1="723" y1="173" x2="762" y2="684">']
 for p,color in [(0,'ffab27'),(.21,'ffea98'),(.43,'ffedb6'),(.65,'eb9424'),(.85,'ffdf77'),(1,'fff4b4')]:
  data.append(f'<stop offset="{p}" stop-color="#{color}"/>')
 data.append('</linearGradient></defs>')
 n=76
 for i in (0,1,3,4,2):
  cx,cy=CENTRES[i]
  sx,sy,theta,x,y=POSE[i]
  pull=1-.068*S(n,56,67)+.048*S(n,69,88)
  tx=cx+(cx-795)*.044*(pull-1)
  transform=f'translate({tx:.4f} {cy}) scale({pull:.6f}) translate({x} {y}) rotate({theta*180/pi:.5f}) scale({sx} {sy}) translate({-cx} {-cy})'
  data.append(f'<g id="glyph{i+1}" transform="{transform}"><title>{"上下五千年"[i]}</title>')
  for j in range(len(LINES[i])):
   data.append(f'<g id="stroke{i+1}_{j+1}">')
   for k,(mode,section) in enumerate(cuts(i,j)):
    points=visible(section,1)
    if not points:continue
    pos=' '.join(f'{a:.1f},{b:.1f}' for a,b in points)
    if k==0:data.append(f'<path d="M{pos}Z" fill="url(#foil)"/>')
    else:
     color,op=colour(mode,k-1)
     data.append(f'<polygon fill="#{color}" opacity="{op}" points="{pos}"/>')
   data.append('</g>')
  data.append('</g>')
 data.append('</svg>')
 target.write_text('\n'.join(data),encoding='utf8')
