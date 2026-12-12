from pathlib import Path
import sys
sys.path.insert(0,str(Path.cwd()/'work/河洛穿云'))
from film import *
w,h=960,540
render=factory(w,h)
file=TMP/'rush.mp4'
cmd=[str(FF),'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','30','-i','pipe:0','-ss','3.400','-i',str(ORIG),'-vf','ass=canal.ass:original_size=1920x1080' if False else 'null','-c:v','libx264','-pix_fmt','yuv420p','-preset','veryfast','-crf','16','-c:a','aac','-shortest',str(file)]
p=subprocess.Popen(cmd,cwd=BASE,stdin=subprocess.PIPE)
try:
 for i in range(102,234):
  p.stdin.write(render(i))
finally:p.stdin.close()
assert p.wait()==0
print(str(file),file.stat().st_size)
