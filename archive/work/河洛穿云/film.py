import moderngl as gl
from ink import *
from action import show
from pull import audit
import subprocess,time,hashlib,shutil
PREV=BASE
OUT=BASE.parents[1]/'outputs'/'河洛穿云'
OUT.mkdir(exist_ok=True,parents=True)
BIG=True
VAR='Cloud'
TITLE='上下五千年·河洛穿云'
ORIG=BASE/'vocal.m4a'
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
def go(cmd,**kw):
 return subprocess.run([str(FF),'-loglevel','error','-y',*map(str,cmd)],check=True,**kw)
def video():
 args=sys.argv
 test='test' in args
 if 'audit' in args:audit()
 w,h=(960,540) if test else (1920,1080)
 render=factory(w,h)
 if 'probe' in args:
  for i in (371,185,194,325,76,218,9,149,177,212,138):print(i,hashlib.sha256(render(i)).hexdigest())
  return
 picture=TMP/(VAR+('test.mkv' if test else 'master.mkv'))
 cmd=[str(FF),'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','30','-i','pipe:0',
   '-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','11','-preset','veryfast','-threads','6','-pix_fmt','yuv444p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',str(picture)]
 if 'mux' not in args:
  p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
  start=time.time();hashes={}
  try:
   if not test and 'audit' in args:
    import json
    ref=json.loads((BASE/'dive-reference.json').read_text(encoding='utf-8'))
    assert sorted(map(int,ref))==list(range(186,214))
    diffs=[]
   for n in range(COUNT):
    d=render(n)
    if not test and 'audit' in args and 186<=n<214:
     if hashlib.sha256(d).hexdigest()!=ref[str(n)]:diffs.append(n)
     if n==213:print('Original dive matched',28-len(diffs),'of 28 before encoding. Other frames:',diffs,flush=True)
    if n in (9,76,138,149,177,185,194,212,218,325,371):hashes[n]=hashlib.sha256(d).hexdigest()
    p.stdin.write(d)
    if n%60==0:print(n,round(time.time()-start,1),flush=True)
  finally:p.stdin.close();res=p.wait()
  if res:raise RuntimeError(res)
  for n,r in reversed(list(hashes.items())):assert hashlib.sha256(render(n)).hexdigest()==r
  print('Random order matches',hashes)
 if not ORIG.exists():raise FileNotFoundError(ORIG)
 dest=TMP if test else OUT
 for clean in (False,True):
  path=dest/(TITLE+('·无字幕' if clean else '')+'.mp4')
  sub=[] if clean else ['-vf','ass=canal.ass']
  go(['-i',picture,'-i',ORIG,*sub,'-map','0:v','-map','1:a','-c:v','libx264','-preset','fast','-crf','18','-threads','6','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:a','copy','-movflags','+faststart','-metadata','title=上下五千年 / '+TITLE,path],cwd=PREV)
  print(path,path.stat().st_size,flush=True)
  if test or 'subonly' in args:break
if __name__=='__main__':video()
