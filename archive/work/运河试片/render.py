from plates import *
import moderngl as gl, numpy as np
import math,time,subprocess,sys,shutil
from scipy.ndimage import gaussian_filter
from math import sin,exp,cos
M=Path(os.environ.get('MEDIA_BIN','tools/ffmpeg/bin'))
ff=str(M/'ffmpeg.exe')
def glsl(x):return (BASE/x).read_text(encoding='utf8')
def sat(x):return max(0,min(1,x))
def smooth(x):x=sat(x);return x*x*(3-2*x)
def bell(x,w):return exp(-(x/w)**2)
def mix(a,b,k):return a+(b-a)*k
# x,y in the lens gate, optical magnification, lateral and vertical travel, elevation above ground, roll.
poses=[
 ((.506,.469,1.158,-.077,-.017,-.095,-.033),(.567,.526,1.237,.070,.021,.109,.010)),
 ((.558,.542,1.240,.120,.016,.087,.006),(.486,.458,1.101,-.075,-.022,-.053,-.004)),
 ((.512,.560,1.205,-.059,.042,-.022,.030),(.484,.510,1.079,.035,-.025,.030,-.011)),
 ((.475,.443,1.079,.047,.0,-.024,-.006),(.457,.391,1.216,-.032,-.021,.047,.0)),
 ((.490,.501,1.191,.059,-.014,-.078,-.050),(.509,.588,1.572,-.097,.080,.125,.025)),
 ((.501,.506,1.159,.026,.024,-.039,.040),(.551,.521,1.300,-.080,-.032,.105,-.003)),
 ((.570,.542,1.265,-.073,.04,.100,-.023),(.511,.527,1.081,.049,-.015,-.04,.005)),
 ((.515,.504,1.073,-.050,.0,-.031,.004),(.548,.447,1.186,.052,-.015,.045,-.014)),
 ((.508,.498,1.185,-.064,.013,.060,.057),(.448,.538,1.130,.05,-.031,-.033,.005)),
 ((.536,.458,1.090,.049,-.018,.015,-.018),(.548,.445,1.130,-.044,.021,-.040,.0)),
 ((.571,.476,1.109,.05,-.001,-.013,-.019),(.624,.432,1.184,-.054,.030,.040,.0)),
]
hits=[122.55,123.124,123.49,123.86,124.63,125.428,125.805,126.58,127.134,127.9,128.70,129.435,129.84,130.244,131.02,131.778,132.548,133.366,133.931,134.621]
def camera(n):
 t=n/FPS;clock=t+START
 i=int(np.searchsorted(FRAMES,n,side='right')-1)
 p=sat((n-FRAMES[i])/(FRAMES[i+1]-FRAMES[i]))
 travel=.54*p+.46*smooth(p)
 if i in (0,6,8):travel=.63*(1-(1-p)**3)+.37*p
 if i==4: travel=.38*p+.62*p**3
 if i==5: travel=p
 if i==10:travel=smooth(sat(p*1.16))
 x,y,mag,tx,ty,tz,a=[mix(v,w,travel) for v,w in zip(*poses[i])]
 kick=max(bell(clock-h,.073) for h in hits)
 kick*=.48 if i in (3,7,10) else 1.
 mag+=kick*.008
 x+=.0019*sin(8*t)+.0006*sin(t*26.4)
 y+=.0026*cos(6.77*t)+.0012*kick*sin(23*t)
 if i==9: y+=.009*sin(15*t)
 # The original images are projected onto the estimated surface; keep silhouettes near their own depth.
 return i,p,(x,y),mag,(tx,ty,tz),a,kick
def preset(prog,**kw):
 for k,v in kw.items():
  if k in prog:prog[k].value=v
def renderer(w,h):
 ctx=gl.create_standalone_context(require=330)
 print('GPU',ctx.info['GL_RENDERER'],w,h,flush=True)
 vp=ctx.program(vertex_shader=glsl('terrain.vert'),fragment_shader=glsl('terrain.frag'))
 pp=ctx.program(vertex_shader=glsl('particles.vert'),fragment_shader="""#version 330
 in vec2 loc; in vec4 col;out vec4 color;
 void main(){float r=dot(loc,loc);color=vec4(col.rgb,col.a*(.58*exp(-r*2.8)+.42*exp(-r*12.)));}""")
 grade=ctx.program(vertex_shader="""#version 330
 in vec2 v;out vec2 uv;void main(){uv=(v+1.)*.5;gl_Position=vec4(v,0.,1.);}""",fragment_shader=glsl('film.frag'))
 quad=ctx.buffer(np.float32([[-1,-1],[1,-1],[-1,1],[1,1]]).tobytes())
 particles=ctx.simple_vertex_array(pp,quad,'vertex')
 post=ctx.simple_vertex_array(grade,quad,'v')
 GX,GY=391,221
 grid=np.stack(np.meshgrid(np.linspace(0,1,GX),np.linspace(0,1,GY)),axis=2).astype('f4')
 faces=np.arange(GX*GY,dtype='i4').reshape(GY,GX)[:-1,:-1,None]+np.int32([0,1,GX,1,GX+1,GX])
 vao=ctx.vertex_array(vp,[(ctx.buffer(grid.tobytes()),'2f','coord')],ctx.buffer(faces.tobytes()))
 def texture(data,components=3,dtype='f1',repeat=False):
  tex=ctx.texture((data.shape[1],data.shape[0]),components,data.tobytes(),dtype=dtype)
  tex.repeat_x=tex.repeat_y=repeat
  tex.filter=(gl.LINEAR,gl.LINEAR)
  return tex
 photoset=photos()
 plates=[texture(img) for img in photoset]
 maps=[]
 for i in range(len(photoset)):
  a=np.load(ASSETS/f'range{i:02d}.npy').astype('float32')
  sm=gaussian_filter(a,1.45 if i in (3,7,10) else .92)
  # Blend contour depth changes over several vertices to limit excessive stretching on disocclusion.
  d=texture(sm,1,'f4');d.build_mipmaps();maps.append(d)
 noise=texture(np.random.default_rng(378).integers(0,256,(512,512),dtype=np.uint8),1,'f1',True)
 noise.use(2);preset(vp,rangeMap=1,plate=0,grain=2,size=(w,h));preset(grade,grain=2,colorPass=3);preset(pp,dimension=(w,h))
 tex=ctx.texture((w,h),4,dtype='f1');tex.repeat_x=tex.repeat_y=False
 world=ctx.framebuffer([tex],ctx.depth_renderbuffer((w,h)))
 film=ctx.simple_framebuffer((w,h),components=4)
 ctx.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
 counts=[295,318,53,65,0,0,230,153,74,178,71]
 def frame(n,coverage=False):
  i,p,center,mag,eye,roll,k=camera(n)
  t=START+n/FPS
  age=(n-FRAMES[i])/FPS
  asp=plates[i].width/plates[i].height
  plates[i].use(0);maps[i].use(1)
  world.use();world.clear(.0,.0,.0,0,depth=1)
  ctx.enable_only(gl.DEPTH_TEST)
  preset(vp,optics=(asp,w/h,mag,roll),axis=center,cam=eye,time=t-START,phase=p,scene=i,kick=k)
  vao.render()
  if coverage:
   raw=world.read(components=4,alignment=1)
   return np.frombuffer(raw,np.uint8).reshape(h,w,4)[:,:,3]==0
  if counts[i]:
   ctx.enable_only(gl.BLEND)
   preset(pp,scene=i,phase=p,seconds=age,gust=k)
   particles.render(gl.TRIANGLE_STRIP,instances=counts[i])
  film.use();tex.use(3);ctx.enable_only(0)
  punch=bell(t-128.67,.081)*.50+bell(t-130.205,.06)*.24+bell(t-131.76,.046)*.13
  slide=(bell(t-123.84,.046)*-.015+bell(t-132.52,.050)*.021+bell(t-133.35,.05)*.014)
  vel=(bell(t-129.432,.097)*.11+bell(t-129.825,.068)*.093+bell(t-128.681,.061)*.047+
       bell(t-125.545,.058)*.044+.012*bell(t-131.775,.09))
  preset(grade,phase=p,scene=i,time=t-START,finalFade=(.7+.3*smooth(n/2))*smooth((COUNT-n-1)/14),flash=punch,
        impulse=k,speed=vel,blur=(slide,.34*slide),lens=(.51,.49),warmth=smooth((t-127.4)/1.26))
  post.render(gl.TRIANGLE_STRIP)
  return film.read(components=3,alignment=1)
 return frame
if __name__=='__main__':
 test='test' in sys.argv
 w,h=(864,422) if test else (W,940)
 shot=renderer(w,h)
 t=time.time()
 if 'coverage' in sys.argv:
  missing=[]
  for n in range(COUNT):
   gap=shot(n,coverage=True)
   if gap.any():
    y,x=np.nonzero(gap)
    missing.append((n,len(x),int(x.min()),int(x.max()),int(y.min()),int(y.max())))
  print('Coverage',COUNT-len(missing),'of',COUNT,'fully covered. Missing pixels (frame,count,x0,x1,y0,y1)', missing[:80])
  sys.exit(int(bool(missing)))
 if test:
  frames=[k for a,b in zip(FRAMES,FRAMES[1:]) for k in [a+1,(a+b)//2,b-2 if b<COUNT else b-16]]
  print('Cuts',FRAMES)
  cmd=[ff,'-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{w}x{h}','-i','pipe:0','-vf','scale=436:214,tile=3x11:padding=3:color=white','-frames:v','1',str(CACHE/'montage.jpg')]
 else:
  frames=range(COUNT)
  cmd=[ff,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-video_size',f'{w}x{h}','-framerate','30','-i','pipe:0','-vf','pad=1920:1080:0:70:black,scale=out_color_matrix=bt709:out_range=tv','-pix_fmt','yuv444p','-c:v','libx264','-threads','5','-crf','11','-preset','veryfast','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',str(CACHE/'picture.mkv')]
 p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 import hashlib
 check={}
 try:
  for n in frames:
   data=shot(n)
   if n in (9,80,121,211,292,336):check[n]=hashlib.sha256(data).hexdigest()
   p.stdin.write(data)
   if not test and n%45==0: print(n,round(time.time()-t,2),flush=True)
 finally:
  p.stdin.close();status=p.wait()
 assert status==0
 print('Elapsed',time.time()-t)
 if check:print('same random access',all(hashlib.sha256(shot(n)).hexdigest()==check[n] for n in reversed(check)))
