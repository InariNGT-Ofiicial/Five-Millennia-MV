from pathlib import Path
import subprocess,sys,time
import emcheck as e
out=Path(__file__).parent
cmd=[str(e.FF),'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','640x360','-r','30','-i','pipe:0','-c:v','libx264','-pix_fmt','yuv420p','-preset','ultrafast','-threads','2','-crf','18',str(out/'roles.mp4')]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
t=time.perf_counter()
for first in (1752,1826,2099,2739,2825,2886,3310,3515,3635):
 for f in range(first,first+39):
  p.stdin.write(e.frame(f/30).tobytes())
p.stdin.close(); assert p.wait()==0
print("351 frames done", time.perf_counter()-t)
