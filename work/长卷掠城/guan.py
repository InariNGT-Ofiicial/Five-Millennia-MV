"""Qin's eastern gateway. Terrain and stage marks share one pinhole projection."""
from ink import *
from terrain_data import mercator
from writing import letters
import moderngl as gl

VERT="""#version 330
uniform sampler2D land;
uniform vec4 eye;
uniform vec4 lens;
out vec2 st;
out float dist;
void main(){
  int row=gl_VertexID/2240;
  ivec2 id=ivec2((gl_VertexID%2240)/2,row+1-gl_VertexID%2);
  vec2 pos=vec2(id)+vec2(0,150);
  st=(pos+.5)/vec2(textureSize(land,0));
  float h=texelFetch(land,id+ivec2(0,150),0).a*92.;
  vec2 u=pos-eye.xy;
  u=mat2(eye.z,-eye.w,eye.w,eye.z)*u;
  dist=(u.y*lens.x+h*lens.y)/1420.;
  float w=1.-dist;
  gl_Position=vec4(u.x*lens.z/800.,(u.y*lens.y-h*lens.x)*lens.z/450.+(lens.w/450.-1.)*w,-dist,w);
}"""
FRAG="""#version 330
in vec2 st;
in float dist;
uniform sampler2D land;
uniform sampler2D rivers;
uniform float ember;
out vec4 result;
void main(){
 vec4 h=texture(land,st);
 vec3 r=texture(rivers,st).bgr;
 float front=1.-smoothstep(-.015,.08,st.x-ember);
 vec3 col=h.rgb;
 col*=vec3(.85+.35*front,1.-.18*front,.99-.28*front);
 float fog=smoothstep(.012,.52,-dist);
 col=mix(col,vec3(.42,.46,.36),.68*fog);
 col=mix(vec3(.09,.14,.16),col,smoothstep(0.,.081,st.x));
 col=mix(col,vec3(.66,.88,.83),r.g*.94);
 col=mix(col,vec3(.90,.45,.13),r.r);
 col+=vec3(.58,.51,.24)*r.b;
 col+=vec3(.94,.34,.03)*r.r*front;
 result=vec4(col.bgr,1.);
}"""

def bronze():
 from scipy.ndimage import gaussian_filter
 h=np.load(BASE/'relief.npz')['metres'][:1350,:1120].astype('f4')
 smooth=gaussian_filter(h,1.26)
 dy,dx=np.gradient(.46*h+.54*smooth)
 shade=np.clip(.54+(.73*dx+.49*dy)/np.sqrt(33**2+dx*dx+dy*dy),0,1)
 slope=np.maximum(0,shade-.56)
 # Cinnabar against oxidised green, projecting the ridge faces and their shadows.
 ao=np.clip(.82+(smooth-gaussian_filter(h,6))*.003,.45,1)
 ridges=.17+.83*np.clip(smooth/940,0,1)
 base=np.stack([14+21*shade,34+51*shade,40+45*shade],-1)*ao[...,None]
 hot=np.clip((slope*1.6+(h-smooth)/410)*ridges,0,1)
 color=base+np.array([232,159,44])*hot[...,None]
 out=np.empty((*h.shape,4),'u1')
 out[:,:,:3]=np.clip(color,0,255)
 out[:,:,3]=np.clip(.085*(.6*smooth+.4*h),0,255)
 return out

def courses():
 # Only the middle reaches. The ribbons suggest a corridor, not a surveyed ancient channel.
 f=cairo.ImageSurface(cairo.FORMAT_ARGB32,2240,2700);c=cairo.Context(f)
 c.scale(2,2);c.set_line_join(cairo.LINE_JOIN_ROUND);c.set_line_cap(cairo.LINE_CAP_ROUND)
 def trace(route,strokes):
  pts=list(zip(*mercator(*zip(*route))))
  p=np.array(pts);u=np.linspace(0,len(p)-1,550)
  x,y=[np.interp(u,np.arange(len(p)),a) for a in p.T]
  for j,col in enumerate(strokes):
   a=.43*np.sin(u*19)+.6*np.cos(u*7.2)
   line(c,*col,list(zip(x+a,y+a*.8)))
 trace([(108.23,34.33),(108.65,34.31),(108.89,34.37),(109.12,34.42),(109.43,34.54),(109.73,34.53),(109.97,34.61),(110.16,34.57),(110.28,34.62)],[('000000',6),('00ff00',2.7)])
 trace([(110.71,33.73),(111.18,34.03),(111.54,34.18),(111.8,34.42),(112.11,34.52),(112.43,34.63),(112.79,34.7),(113.09,34.83)],[('000000',5.2),('00ff00',2.2)])
 trace([(110.43,37.5),(110.49,36.94),(110.46,36.45),(110.41,36.1),(110.58,35.79),(110.52,35.51),(110.62,35.32),(110.32,34.98),(110.28,34.76),(110.28,34.62),(110.45,34.58),(110.67,34.62),(110.85,34.69),(111.14,34.8),(111.34,34.83),(111.5,34.94),(111.74,34.92),(111.83,34.98),(112.08,34.89),(112.22,34.93),(112.4,34.87),(112.57,34.91),(112.74,34.84),(113.1,34.83),(113.49,34.95),(114.2,35.14),(114.75,35.43)],[('000000',10),('bc0000',7),('ff00ff',2.8)])
 f.flush();return bytes(f.get_data())

class Terrain:
 def __init__(self,ctx,w,h):
  self.ctx=ctx;self.w=w;self.h=h
  self.land=bronze()
  self.target=ctx.simple_framebuffer((w,h),components=4)
  self.prog=ctx.program(vertex_shader=VERT,fragment_shader=FRAG)
  self.tex=ctx.texture((1120,1350),4,self.land.tobytes())
  self.river=ctx.texture((2240,2700),4,courses())
  self.prog['land'].value=2;self.prog['rivers'].value=3
  # An indexed, degenerate connector joins each pair of adjacent triangle strips.
  idx=np.arange(2240*1170,dtype='u4').reshape(-1,2240)
  self.buf=ctx.buffer(np.pad(idx,((0,0),(1,1)),mode='edge').tobytes())
  self.va=ctx.vertex_array(self.prog,[],self.buf)
 def draw(self,c,t):
  p=S(t,52.93,53.98);r=S(t,54.6,56.24);g=lin(t,52.93,56.2)
  cx=439+22*g-12*(1-p)+102*r*r;cy=701-15*g
  theta=.22*(1-p)+.095-.10*r
  pitch=.48+.25*p-.305*r
  z=1.72+1.22*(1-p)+.064*g+.74*r*r
  oy=434+20*p-43*r
  co,si=cos(theta),sin(theta);u,v=cos(pitch),sin(pitch)
  self.prog['eye'].value=cx,cy,co,si
  self.prog['lens'].value=u,v,z,oy
  self.prog['ember'].value=1.1*S(t,54.12,55.92)-.1
  ctx=self.ctx;self.target.use();self.target.clear(.16,.14,.09,1)
  self.tex.use(2);self.river.use(3);ctx.enable(gl.DEPTH_TEST)
  self.va.render(gl.TRIANGLE_STRIP);ctx.disable(gl.DEPTH_TEST)
  data=bytearray(self.target.read(components=4,alignment=1))
  image=cairo.ImageSurface.create_for_data(data,cairo.FORMAT_RGB24,self.w,self.h)
  with at(c,0,0,1600/self.w,0,900/self.h):
   c.set_source_surface(image);c.get_source().set_extend(cairo.EXTEND_PAD);c.paint()
  def project(lon,lat):
   x,y=mercator(lon,lat)
   h=self.land[round(y),round(x),3].item()*92/255
   dx=x-cx;dy=y-cy
   tx=co*dx+si*dy;ty=co*dy-si*dx
   k=z/(1-(ty*u+h*v)/1420)
   return 800+k*tx,oy+k*(ty*v-h*u),k
  return project
_map=None
def bind(ctx,w,h):
 global _map
 _map=(ctx,w,h)
def tower(c,x,y,k,fort):
 with at(c,x,y,k):
  oval(c,'140e09',0,4,59 if fort else 39,9,.8)
  if fort:
   for side in (-1,1):
    with at(c,side*23,0,side,0,1):
     poly(c,'90502a',[(0,0),(67,-10),(67,-25),(0,-16)])
     for i in range(7):box(c,'d4984e',10*i,-19-i*1.5,6,5)
     stroke(c,Y,(1,-16),(67,-25),2.3,1)
  box(c,'a44624',-26,-26,52,27);box(c,'f1a648',-22,-26,44,23)
  box(c,D,-7,-18,14,20)
  for j in range(2 if fort else 1):
   with at(c,0,-26-j*17,1-.15*j):
    box(c,'532323',-21,-15,42,14)
    for i in range(4):box(c,W,i*11-18,-14,4,11)
    p=[(-37,-15),(-22,-14,-16,-21,-12,-28),(12,-28),(16,-21,22,-14,37,-15),(27,-10),(-27,-10)]
    poly(c,K,p);line(c,Y,2,p)
  stroke(c,W,(-26,0),(27,0),3,1)
def corridor(c,t,flame,glow):
 global _map
 if isinstance(_map,tuple):_map=Terrain(*_map)
 P=_map.draw(c,t)
 for lon,lat,label,size in [(110.15,35.27,'黄河',43),(109.54,34.69,'渭水',38),(111.72,34.22,'崤山',43)]:
  x,y,_=P(lon,lat)
  letters(c,label,x,y,size,'dcd798',0,op=.94*S(t,53.58,53.9)*(1-S(t,55.32,55.77)),edge=4)
 for j,(a,b,word) in enumerate([(108.87,34.41,'咸阳'),(110.93,34.64,'函谷关'),(112.44,34.68,'洛邑')]):
  x,y,z=P(a,b)
  fort=j==1
  o=S(t,53.13+.13*abs(j-1),53.56+.2*abs(j-1))*(1-S(t,55.41,55.83))
  o*=S(x,74,139)*(1-S(x,1460,1527))
  if o<.01:continue
  k=(1.06 if fort else .84)*min(1.26,z/1.8)
  glow(c,x,y-10,92,'ec9431',o*.8)
  tower(c,x,y,k*o,fort)
  letters(c,word,x,y-(111 if fort else 83)*k,67 if fort else 58,'ffdf91',0,op=o,edge=7)
 for j in range(51):
  lon=108.41+j*.094
  lat=(34.42+.085*(lon-108.4)+.11*sin(j*3.74) if j%3 else 35.25+.13*sin(j*1.96))
  a,b,k=P(lon,lat)
  burn=S(t,54.23+.023*j,54.65+.023*j)
  if abs(lon-108.87)<.20 or abs(lon-110.93)<.17 or abs(lon-112.44)<.17:burn*=.42+.58*S(t,55.36,55.88)
  if burn>.01:
   flame(c,a,b,(.13+.21*sin(j*64)**2)*k*.52*burn,t+j)
 # The last vertical tear in the silk is the first slit of light above the pass.
 if t<53.47:
  spread=974*(S(t,52.93,53.47)+1-S(t,52.54,52.96))
  for k in (-1,1):
   pts=[(800+k*(spread+41*sin(i*61)),i*58-55) for i in range(19)]
   poly(c,'09151b',pts+[(800+k*1240,989),(800+k*1240,-100)])
   line(c,Y,6,pts)
   for j in range(3):line(c,'874324',4,[(x+k*18*j,y) for x,y in pts],.92)
