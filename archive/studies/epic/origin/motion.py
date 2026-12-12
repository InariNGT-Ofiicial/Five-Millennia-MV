from pathlib import Path
import sys,subprocess,hashlib
sys.path.insert(0,str(Path.cwd()/'work/山河长卷'))
from ink import *
import origin
out=Path(__file__).parent/'motion.mp4'
w,h=640,360
p=subprocess.Popen([sys.argv[1],'-v','error','-y','-f','rawvideo','-video_size','640x360','-pixel_format','bgra','-r','30','-i','pipe:0','-c:v','libx264','-preset','ultrafast','-threads','2','-crf','17','-pix_fmt','yuv420p',str(out)],stdin=subprocess.PIPE)
seen={}
for i in (list(range(96,150))+list(range(285,327))+list(range(586,650))+list(range(1410,1460))+list(range(1551,1588))):
 f,c=surface(w,h);origin.draw(c,i/30);f.flush();p.stdin.write(f.get_data());seen[i]=hashlib.sha256(f.get_data()).hexdigest()
p.stdin.close();assert p.wait()==0
for i in [1443,320,141,1586,638]:
 f,c=surface(w,h);origin.draw(c,i/30);f.flush()
 assert hashlib.sha256(f.get_data()).hexdigest()==seen[i]
print(out, len(seen),len(set(seen.values())),out.stat().st_size)
