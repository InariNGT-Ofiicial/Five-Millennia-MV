import moderngl as gl
from ink import *
from palace import opening
from verses import mother,exam,redcut
from river import canal
from shore import haul
from pull import audit
import subprocess,time,hashlib,shutil
PREV=BASE.parent/'运河试片'
OUT=BASE.parents[1]/'outputs'/'运河样片'
OUT.mkdir(exist_ok=True,parents=True)
TITLE='运河·木刻动画'
ORIG=OUT/'运河·原唱样片.mp4'
SCORE=[1,19,31,41,64,89,99,122,140,163,181,186,196,209,214,221,232,242,256,273,279,301,310,326,344,364]
def stage(c,n):
 if n<92:opening(c,n)
 elif n<186:mother(c,n)
 elif n<232:canal(c,n)
 elif n<279:exam(c,n)
 else:haul(c,min(n,373))
 if 85<n<100:redcut(c,n)
def factory(w,h):
 ctx=gl.create_standalone_context(require=330)
 print(ctx.info['GL_RENDERER'],w,h)
 sh=ctx.program(vertex_shader="""#version 330
 in vec2 v;out vec2 uv;void main(){uv=(v+1.)*.5;gl_Position=vec4(v,0.,1.);}""",fragment_shader=(BASE/'paper.frag').read_text(encoding='utf-8'))
 vbo=ctx.buffer(np.float32([[-1,-1],[1,-1],[-1,1],[1,1]]).tobytes())
 quad=ctx.simple_vertex_array(sh,vbo,'v')
 tile=ctx.texture((512,512),1,np.random.default_rng(15).integers(0,256,(512,512),np.uint8).tobytes())
 tile.use(1)
 tex=ctx.texture((w,h),4);tex.repeat_x=tex.repeat_y=False
 tex.use(0)
 film=ctx.simple_framebuffer((w,h),components=4)
 film.use()
 sh['size'].value=(w,h);sh['paint'].value=0;sh['noiseMap'].value=1
 def render(n):
  f,c=surface(w,h)
  beat=max(bell(n-i,1.95) for i in SCORE)
  flare=.37*bell(n-41,2.4)+.49*bell(n-186,3.1)+.22*bell(n-214,2.4)+.29*bell(n-232,2.4)+.25*bell(n-279,1.8)+.21*bell(n-364,3.3)
  speed=.039*bell(n-41,2.4)+.042*bell(n-186,3.3)+.018*bell(n-206,6.2)+.038*bell(n-326,3.)
  shake=1+.009*beat+.044*bell(n-42,3)+.023*bell(n-278,3)+.017*bell(n-365,3)
  with at(c,800,448,shake):
   c.translate(-800,-448)
   stage(c,n)
  f.flush()
  tex.write(f.get_data())
  sh['time'].value=n/30;sh['flare'].value=flare;sh['speed'].value=speed;sh['beat'].value=beat
  sh['gain'].value=(.78+.22*S(n,0,2))*(1-S(n,374,386))
  sh['flow'].value=(.023*bell(n-92,3)+.026*bell(n-214,2)+.016*bell(n-232,2)+.015*bell(n-278,2),0)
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
  for i in (363,197,294,27,109,262):print(i,hashlib.sha256(render(i)).hexdigest())
  return
 picture=TMP/('test.mkv' if test else 'master.mkv')
 cmd=[str(FF),'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','30','-i','pipe:0',
   '-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','11','-preset','veryfast','-threads','6','-pix_fmt','yuv444p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',str(picture)]
 if 'mux' not in args:
  p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
  start=time.time();hashes={}
  try:
   for n in range(COUNT):
    d=render(n)
    if n in (27,109,197,262,294,363):hashes[n]=hashlib.sha256(d).hexdigest()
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
  go(['-i',picture,'-i',ORIG,*sub,'-map','0:v','-map','1:a','-c:v','libx264','-preset','fast','-crf','16','-threads','6','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:a','copy','-movflags','+faststart','-metadata','title=上下五千年 · 运河 / 木刻动画',path],cwd=PREV)
  print(path,path.stat().st_size,flush=True)
  if test:break
if __name__=='__main__':video()
