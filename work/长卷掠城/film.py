import moderngl as gl
from ink import *
from action import show
from pull import audit
import subprocess,time,hashlib,shutil
BIG=True
SCORE=[1,19,31,41,64,89,99,122,140,163,181,186,196,209,214,221,232,242,256,273,279,301,310,326,344,364]
def factory(w,h):
 ctx=gl.create_standalone_context(require=330)
 print(ctx.info['GL_RENDERER'],w,h)
 vertex="""#version 330
 in vec2 v;out vec2 uv;void main(){uv=(v+1.)*.5;gl_Position=vec4(v,0.,1.);}"""
 vbo=ctx.buffer(np.float32([[-1,-1],[1,-1],[-1,1],[1,1]]).tobytes())
 fragment=(BASE/'paper.frag').read_text(encoding='utf-8')
 def pipeline(source):
  sh=ctx.program(vertex_shader=vertex,fragment_shader=source)
  sh['size'].value=(w,h);sh['paint'].value=0;sh['noiseMap'].value=1
  return sh,ctx.simple_vertex_array(sh,vbo,'v')
 # Isolate the three transition frames to keep the original cloud arithmetic.
 aerial=pipeline(fragment)
 transition=pipeline(fragment.replace('#version 330','#version 330\n#define PREROLL'))
 tile=ctx.texture((512,512),1,np.random.default_rng(15).integers(0,256,(512,512),np.uint8).tobytes())
 tile.use(1)
 tex=ctx.texture((w,h),4);tex.repeat_x=tex.repeat_y=False
 tex.use(0)
 film=ctx.simple_framebuffer((w,h),components=4)
 film.use()
 def render(n):
  sh,quad=transition if 183<=n<186 else aerial
  f,c=surface(w,h)
  sh['scaleShot'].value=0. if 47<=n<=92 or 146<=n<183 else 1.0
  beat=max(bell(n-i,1.95) for i in SCORE)
  hit=1. if BIG else .52
  flare=hit*(.205*bell(n-31,1.28)+.19*bell(n-46,1.84)+.33*bell(n-177,1.5)+.1*bell(n-186,1.5)+.16*bell(n-214,2.16)+.12*bell(n-232,1.6)+.14*bell(n-279,1.6)+.20*bell(n-363,1.19))
  speed=hit*(.07*bell(n-31,1.86)+.028*bell(n-48,2.34)+.047*bell(n-186,3.3)+.022*bell(n-206,6.2)+.053*bell(n-290,4.)+.036*bell(n-330,3.7)+.048*bell(n-363,1.66))
  if 146<=n<186:
   flare+=.16*bell(n-151,1.27)-.18*bell(n-177,1.5)
   speed+=.015*bell(n-179,2.94)*S(n,177,180)
  shake=1+.006*beat+hit*(.056*bell(n-31,2)+.022*bell(n-177,1.6)+.028*bell(n-279,2)+.037*bell(n-363,3))
  tremor=hit*(bell(n-33,3.9)+.57*bell(n-281,3.1)+.72*bell(n-365,2.7))
  with at(c,800+6*tremor*sin(n*2.21),448+4*tremor*cos(n*2.1),shake+.015*tremor,.004*tremor*sin(n*2.93)):
   c.translate(-800,-448)
   show(c,n,BIG)
  f.flush()
  tex.write(f.get_data())
  sh['time'].value=n/30;sh['flare'].value=flare;sh['speed'].value=speed;sh['beat'].value=beat
  sh['gain'].value=(.78+.22*S(n,0,2))*(1-S(n,379 if BIG else 374,386))
  sh['flow'].value=(.023*bell(n-92,3)+.026*bell(n-214,2)+.016*bell(n-232,2)+.007*bell(n-278,1.6),0)
  quad.render(gl.TRIANGLE_STRIP)
  return film.read(components=3,alignment=1)
 return render

