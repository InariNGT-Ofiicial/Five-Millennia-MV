"""Render into discrete H.264 shots. All clocks are absolute, including the paper pass."""
from ink import *
from score import PARTS,COUNT,RATE
import subprocess,importlib,time,hashlib,json
import moderngl as gl
from concurrent.futures import ThreadPoolExecutor
from shutil import disk_usage
from PIL import Image
OUT=Path(os.getenv('MV_OUTPUT',BASE.parents[1]/'outputs'/'上下五千年·飞白版'))
OUT.mkdir(exist_ok=True,parents=True)
PIECES=TMP/'scenes'
PIECES.mkdir(exist_ok=True,parents=True)
AUDIO=TMP/'song.mp3'
TIME=np.load(BASE/'pulses.npy')
SHOTS={a:(g,x,y) for a,g,x,y in PARTS}
from lens import expose
def engine(name,w=1920,h=1080):
 if name=='canal':
  from film import factory
  fn=factory(w,h)
  return lambda n:fn(n-3674)
 draw=importlib.import_module(name).draw
 ctx=gl.create_standalone_context(require=330)
 sh=ctx.program(vertex_shader="""#version 330
 in vec2 v;out vec2 uv;void main(){uv=(v+1.)*.5;gl_Position=vec4(v,0.,1.);}""",fragment_shader=(BASE/'paper.frag').read_text('utf8'))
 buf=ctx.buffer(np.float32([[-1,-1],[1,-1],[-1,1],[1,1]]).tobytes())
 quad=ctx.simple_vertex_array(sh,buf,'v')
 tile=ctx.texture((512,512),1,np.random.default_rng(15).integers(0,256,(512,512),np.uint8).tobytes())
 tile.use(1)
 tex=ctx.texture((w,h),4);tex.repeat_x=tex.repeat_y=False;tex.use(0)
 frame=ctx.simple_framebuffer((w,h),components=4);frame.use()
 if name=='empires':
  from guan import bind
  bind(ctx,w,h)
 sh['size'].value=(w,h);sh['paint'].value=0;sh['noiseMap'].value=1
 sh['scaleShot'].value=0.
 def render(n):
  # A pulse changes light and framing only. Never stretch the master vocal.
  seconds=n/RATE
  kick,syllable,level=TIME[:,n]
  flare,speed,kickcam,flow=expose(name,n)
  beat=float(.52*kick+.48*syllable);push=kickcam*5.8
  f,c=surface(w,h)
  box(c,D,0,0,1600,900)
  zoom=1.004+.0015*beat+.039*push
  with at(c,800+push*4.51*sin(n*2.2),450+push*3.78*cos(n*1.91),zoom,.003*push*cos(n*1.8)):
   c.translate(-800,-450)
   if name=='origin' and seconds<3.38:
    from firstlight import prologue
    prologue(c,seconds,draw)
   else:draw(c,seconds)
  f.flush();tile.use(1);tex.use(0);tex.write(f.get_data())
  sh['time'].value=seconds;sh['flare'].value=flare
  sh['speed'].value=speed;sh['beat'].value=beat
  sh['gain'].value=(.98+.02*float(level))*(.68+.32*S(n,0,5))*(1-S(n,8456,8463))
  sh['flow'].value=flow
  frame.use();quad.render(gl.TRIANGLE_STRIP)
  pixels=frame.read(components=4,alignment=1)
  if name=='capital' and 170.57<seconds<174.71:
   from golden_plate import insert
   pixels=insert(pixels,w,h,seconds)
  return pixels
 return render
def encode(name):
 group,start,end=SHOTS[name]
 target=PIECES/(name+'.mp4')
 tmp=PIECES/(name+'.working.mp4')
 refs=json.loads((BASE/'dive-reference.json').read_text()) if group=='canal' else {}
 started=time.monotonic()
 pix='rgb24' if group=='canal' else 'rgba'
 cmd=[FF,'-v','error','-y','-threads','1','-f','rawvideo','-s','1920x1080','-pix_fmt',pix,'-r','30','-i','pipe:0','-filter_threads','1','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-threads','3','-crf','16','-preset','veryfast','-g','60','-video_track_timescale','30000',tmp]
 fn=engine(group)
 p=subprocess.Popen(list(map(str,cmd)),stdin=subprocess.PIPE,bufsize=10*1024*1024)
 stamps={};mismatch=[]
 try:
  for n in range(start,end):
   data=fn(n)
   if n in (start,start+(end-start)//2,end-1):
    stamps[str(n)]=hashlib.sha256(data).hexdigest()
   if str(n-start) in refs and hashlib.sha256(data).hexdigest()!=refs[str(n-start)]:mismatch.append(n)
   p.stdin.write(data)
   if (n-start+1)%60==0:print(name,n-start+1,'/',end-start,round(time.monotonic()-started,2),flush=True)
 finally:
  p.stdin.close();rc=p.wait()
 if rc:raise RuntimeError((name,rc))
 for i in list(stamps)[::-1]:
  if hashlib.sha256(fn(int(i))).hexdigest()!=stamps[i]:raise ValueError('Non-repeatable frame '+i)
 tmp.replace(target)
 report={'start':start,'end_exclusive':end,'size':target.stat().st_size,'seconds':round(time.monotonic()-started,3),'hash':stamps,'original_dive_difference':mismatch}
 target.with_suffix('.json').write_text(json.dumps(report,indent=2))
 print(name,'READY',report['seconds'],'seconds',mismatch,flush=True)
def dispatch(names,workers=4):
 jobs=[]
 for token in names:
  if token in SHOTS:jobs.append(token)
  else:
   found=[k for k in SHOTS if SHOTS[k][0]==token or token=='all']
   if not found:raise KeyError(token)
   jobs+=found
 def task(id):
  path=PIECES/(id+'.log')
  with path.open('w') as stream:
   r=subprocess.run([sys.executable,'-X','utf8','-B','-u',__file__,'one',id],stdout=stream,stderr=subprocess.STDOUT)
  print(id,'OK' if not r.returncode else path.read_text(encoding='utf8',errors='replace')[-1200:],flush=True)
  return r.returncode
 with ThreadPoolExecutor(workers) as pool:
  codes=list(pool.map(task,dict.fromkeys(jobs)))
 if any(codes):raise SystemExit(1)
def sample(group,times,w=480,cols=3,tag='board'):
 h=round(w*9/16)
 fn=engine(group,w,h)
 sheet=Image.new('RGB',((w+3)*cols,(h+3)*math.ceil(len(times)/cols)),(239,222,174))
 for j,t in enumerate(times):
  data=fn(round(t*30))
  tile=Image.frombytes('RGB' if group=='canal' else 'RGBA',(w,h),data)
  sheet.paste(tile,((w+3)*(j%cols),(h+3)*(j//cols)))
 sheet.save(TMP/(tag+'.jpg'),quality=92)
if __name__=='__main__':
 op=sys.argv[1]
 if op=='one':encode(sys.argv[2])
 if op=='run':dispatch(sys.argv[3:],int(sys.argv[2]))
 if op=='sample':sample(sys.argv[2],list(map(float,sys.argv[6:])),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5])
