import sys,json,subprocess,base64,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
here=Path(__file__).resolve().parent
home=here.parents[1]
out=home/'方案'
video=out/'战国四句·动态分镜.mp4'
pagefile=out/'战国四句·分镜台.html'
ff=Path('tools/ffmpeg/bin')
exe='C:/Program Files/Google/Chrome/Application/chrome.exe'
t=json.loads((home/'素材/MV时间索引.json').read_text(encoding='utf8'))['cues']
assert [t[i]['start_ms'] for i in range(42,47)]==[65290,66930,68520,70000,71590]
src=here/'desk.html'
markup=src.read_text(encoding='utf-8') if src.exists() else '<!DOCTYPE html><meta charset=utf-8><canvas width=1920 height=1080></canvas><script>/*SCENE*/</script>'
code='\n'.join((here/(s+'.js')).read_text(encoding='utf8') for s in ['scene','objects','motion'])
pagefile.write_text(markup.replace('/*SCENE*/',code),encoding='utf8')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=exe,headless=True,args=['--disable-background-networking','--use-angle=d3d11','--enable-gpu'])
 page=b.new_page(viewport={'width':1280,'height':900})
 errors=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto(pagefile.as_uri())
 if errors:raise RuntimeError(errors)
 def frame(n,words=True):
  return base64.b64decode(page.evaluate("""([n,w])=>{draw(n/30,w);return document.querySelector('canvas').toDataURL('image/jpeg',0.975).split(',')[1]}""",[n,words]))
 if 'export' in sys.argv:
  pff=subprocess.Popen([str(ff/'ffmpeg.exe'),'-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','pipe:0','-an','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-crf','16','-preset','fast','-movflags','+faststart',str(video)],stdin=subprocess.PIPE)
  checks={}
  try:
   for n in range(189):
    data=frame(n)
    if n in (12,50,72,104,138,165):checks[n]=hashlib.sha256(data).hexdigest()
    pff.stdin.write(data)
  finally:
   pff.stdin.close();status=pff.wait()
  assert status==0
  print('Random seeks match',all(hashlib.sha256(frame(n)).hexdigest()==checks[n] for n in reversed(checks)))
  subprocess.run([str(ff/'ffprobe.exe'),'-v','error','-show_entries','stream=width,height,nb_frames,r_frame_rate,duration,codec_name','-of','json',str(video)],check=True)
  subprocess.run([str(ff/'ffmpeg.exe'),'-v','error','-xerror','-i',str(video),'-f','null','-'],check=True)
 else:
  frames=[8,23,43,51,65,81,96,99,114,130,138,141,144,153,166,188]
  subprocess.run([str(ff/'ffmpeg.exe'),'-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','pipe:0','-vf','scale=456:256,tile=4x4:padding=3:color=white','-frames:v','1',str(here/'check.png')],input=b''.join(frame(n) for n in frames),check=True)
  for n in (25,75,114,176):(here/f'f{n}.jpg').write_bytes(frame(n))
  page.evaluate("draw(.6)");page.screenshot(path=here/'desktop.png')
 assert not errors,errors
 b.close()
