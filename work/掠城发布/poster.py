"""Original static key art for 掠城版. Generate directly from the film's drawing code."""
from pathlib import Path
import sys,os,subprocess
here=Path(__file__).resolve().parent
film=Path(os.environ.get('MV_SOURCE',here.parent/'长卷掠城'))
sys.path.insert(0,str(film))
from ink import *
from writing import letters, rub
import firstlight as dragon
from inscription_ink import put
from refrain import glint
from mountains import sun
from rush import outrider
from capital_city import bloom,goldleaf
import dawn_tang
import moderngl as gl

def paintplate(art,width,height):
 # Coordinates stay 1600 units wide. Each format has independent composition.
 h=1600*height/width
 pic=cairo.ImageSurface(cairo.FORMAT_ARGB32,width,height)
 c=cairo.Context(pic);c.scale(width/1600,width/1600)
 c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_join(cairo.LINE_JOIN_ROUND)
 art(c,h);pic.flush()
 ctx=gl.create_standalone_context(require=330)
 sh=ctx.program(vertex_shader="""#version 330
 in vec2 v;out vec2 uv;void main(){uv=(v+1.)*.5;gl_Position=vec4(v,0.,1.);}""",fragment_shader=(film/'paper.frag').read_text('utf8'))
 quad=ctx.simple_vertex_array(sh,ctx.buffer(np.float32([[-1,-1],[1,-1],[-1,1],[1,1]]).tobytes()),'v')
 tile=ctx.texture((512,512),1,np.random.default_rng(15).integers(0,256,(512,512),np.uint8).tobytes())
 tile.use(1)
 tex=ctx.texture((width,height),4,bytes(pic.get_data()))
 tex.repeat_x=tex.repeat_y=False;tex.use(0)
 frame=ctx.simple_framebuffer((width,height),components=4);frame.use()
 for k,val in dict(size=(width,height),paint=0,noiseMap=1,scaleShot=0.,time=2.53,flare=.009,speed=0.,beat=.31,gain=1.0,flow=(0.,0.)).items():
  sh[k].value=val
 quad.render(gl.TRIANGLE_STRIP)
 raw=frame.read(components=4,alignment=1)
 ctx.release()
 return raw

def save(art,out,width,height,quality):
 raw=paintplate(art,width,height)
 base=[str(FF),'-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{width}x{height}','-i','pipe:0','-frames:v','1']
 extra=['-pix_fmt','yuvj444p','-q:v',str(quality)] if out.suffix=='.jpg' else ['-pix_fmt','rgb24']
 subprocess.run(base+extra+[str(out)],input=raw,check=True)
 print(out.name,width,height,out.stat().st_size)

def glaze(c,h,y0,y1,stops,x=False):
 g=cairo.LinearGradient(y0,0,y1,0) if x else cairo.LinearGradient(0,y0,0,y1)
 for q,color,a in stops:g.add_color_stop_rgba(q,*rgb(color),a)
 box(c,g,-4,-4,1608,h+8)

def sparks(c,h,seed,num):
 rng=random.Random(seed)
 for j in range(num):
  x=rng.uniform(-64,1630);y=rng.uniform(0,h)
  r=.45+rng.random()**3*2
  stroke(c,rng.choice(['ffe793','c74c13','ff942c','ffd153']),(x,y),(x+11*r,y-4*r),2.1*r,.05,rng.uniform(.22,.84))

def seal(c,x,y,s,tilt=.03):
 with at(c,x,y,s,tilt):
  rub(c,-32,-90,64,180,'ba2614',1,17)
  line(c,'ffcc72',1.6,[(-28,-85),(28,-85),(28,85),(-28,85),(-28,-85)])
  letters(c,'小少焱',0,0,54,'ffefba',1,space=.96,vertical=True)

def title(c,x,y,s,angle=0,stretch=1):
 with at(c,x,y,s,angle,s*stretch):
  c.translate(-815,-485)
  for i in (0,1,3,4,2):
   for layer in range(2):put(c,2.54,i,layer)
  seal(c,1475,618,1)
  glint(c,834,543,84,'fff8ce')

def stacked(c,x,y,s):
 with at(c,x,y,s,-.047):
  for order,xx,yy,scale in [([0,1],0,-6,1.052),([3,4,2],-374,485,.837)]:
   with at(c,xx,yy,scale,0,.86*scale):
    for i in order:
     for layer in range(2):put(c,2.54,i,layer)
  seal(c,706,318,.956)

def dragon_face(c,x,y,z,tilt,t=1.6):
 for j,d in enumerate([.955,1,1.034]):
  with at(c,x,y,z*d,tilt):
   for k in [-1,1]:
    with at(c,0,0,k,0,1):
     (dragon.mane,dragon.visage,dragon.roar)[j](c,t,.32,k)
 with at(c,x,y,z,tilt):
  for k in [-1,1]:
   with at(c,k*158,-18,1,-.12*k):
    stroke(c,'ffc53a',(-122,0),(161,0),3,.11,.5)
    glint(c,k*37,-11,25,'fff39c')

def legend(c,h):
 vertical=h>1500;qt=h>1000
 box(c,grad(0,0,0,h,'19272c','961e0d','dc4914','0a2127'),0,0,1600,h)
 if vertical:
  with at(c,800,h-474,1.11):
   c.translate(-800,-450);dawn_tang.sweep(c,140.76,None)
 with at(c,800,421 if not qt else (549 if not vertical else 668),1.17 if not vertical else 1.55):
  c.translate(-800,-450)
  dragon.sun(c,1.58)
  with at(c,800,398,.92,-.14):
   c.translate(-800,-450)
   dragon.coil(c,1.62)
 dragon_face(c,799,257 if not qt else 341 if not vertical else 590,1.252 if not qt else 1.373 if not vertical else 1.56,-.046,1.55)
 ty=583 if not qt else 795 if not vertical else 1204
 if vertical:
  glaze(c,h,840,1570,[(0,'051820',0),(.42,'06181c',.98),(.72,'0b2027',.90),(1,'0b2027',0)])
 else:
  glaze(c,h,ty-315,h,[(0,'061217',0),(.34,'051215',.81),(.53,'071217',.93),(.78,'071217',.81),(1,'0a2526',.42)])
 sparks(c,h,31,131)
 title(c,791,ty,.91,-.024,.89 if not qt else 1.04 if not vertical else 1.08)

def cavalier(c,h):
 tall=h>1500; q=h>1000
 box(c,grad(0,0,0,h,'09222a','1a4744','ad3317','552219'),0,0,1600,h)
 cx=1140 if not tall else 865
 cy=h*.413 if not tall else 610
 sun(c,cx,cy,334 if not q else 424 if not tall else 548,False,1.94)
 for i in range(6):clouds(c,11.6,i*475,cy-142+108*i,1.31,'ed9338',.52,i+7)
 for j in range(3):
  with at(c,(-308 if tall else -514 if q else -480)-93*j,cy+235+j*86,.91):
   c.set_source_surface(dawn_tang.skyline(j),0,-535);c.paint()
 t=172.78
 with at(c,1145 if not q else 1163 if not tall else 806,cy+(-11 if not tall else -3),1.35 if not q else 1.44 if not tall else 2.0,-.02):
  c.translate(-806,-368)
  outrider(c,t,True)
 for i in range(19):
  x=84*i+73*cos(i*2.8);r=(109+94*sin(i*5.7)**2)
  bloom(c,x,h+42+76*sin(i*.91),r,1,6.7,i)
 if not tall:
  glaze(c,h,111,1008,[(0,'031e24',.99),(.40,'08171d',.91),(.67,'0a191d',.43),(1,'0a191d',0)],True)
  sparks(c,h,60,102)
  stacked(c,37,-45 if not q else 49,.811 if not q else .86)
 else:
  glaze(c,h,1020,2044,[(0,'051820',0),(.46,'06181c',.98),(.78,'03181b',.89),(1,'0a2324',0)])
  title(c,795,1543,.914,-.033,1.14)
 for j in range(13):
  y=cy+129+348*cos(j*9.3)
  x=840+743*sin(j*7.56)
  if x>740 and abs(x-cx)<332:continue
  goldleaf(c,x,y,.36+.34*sin(j*9.4)**2,2*j,j+5,j)

FORMATS=[('横版16比9',2560,1440),('横版4比3',1920,1440),('竖版3比4',1440,1920)]
if __name__=='__main__':
 directory=Path(sys.argv[1]);directory.mkdir(exist_ok=True,parents=True)
 for typ,art in [('龙首',legend),('骑将',cavalier)]:
  for j,(label,w,h) in enumerate(FORMATS):
   if len(sys.argv)>3 and typ+str(j) not in sys.argv[3:]:continue
   if sys.argv[2]=='try':w,h=w//4,h//4
   save(art,directory/f'{typ}·{label}.jpg',w,h,2)
