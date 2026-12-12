from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import json,subprocess,sys,os,re,tempfile
root=Path.cwd()
source=root/'work/长卷掠城'
dest=Path(os.environ['MV_OUTPUT'])
bundle=dest/'掠城版·源码与地形.zip'
files=sorted(p for p in source.iterdir() if p.name!='compare.py' and p.suffix in {'.py','.frag','.npz','.npy','.json','.ass','.lrc','.txt','.md','.html','.tsv'})
files.extend(sorted(p for p in dest.iterdir() if p.suffix in {'.ass','.html','.jpg','.svg','.md'}))
with ZipFile(bundle,'w',compression=ZIP_DEFLATED,compresslevel=5) as z:
 for p in files:
  rel=p.relative_to(root).as_posix() if p.parent==source else 'outputs/上下五千年·掠城版/'+p.name
  data=p.read_bytes()
  if p.suffix=='.py':
   s=data.decode('utf8')
   if p.name in ('terrain_data.py','ink.py'):
    s=s.replace('r"render"', "str(BASE.parents[1]/'render')").replace("r'render'", "str(BASE.parents[1]/'render')")
    s=s.replace("'tools/ffmpeg/bin/'","'.'")
   assert 'private/home/' not in s and 'private/work/' not in s and 'private/data/' not in s,p
   compile(s,rel,'exec')
   data=s.encode('utf-8')
  z.writestr(rel,data)
 z.writestr('先读我.md',(source/'制作与复现.md').read_bytes())
with ZipFile(bundle) as z:
 assert z.testzip() is None
 print('zip',len(z.namelist()),bundle.stat().st_size)
 target=Path(__file__).parent/'unpacked_rush'
 z.extractall(target)
env=dict(os.environ,OPENBLAS_NUM_THREADS='1')
env.pop('WOOD_TEMP',None);env.pop('MV_OUTPUT',None)
script="""from epic import *
from hero_titles import make
from folios import player
old=(OUT/'人物题记.ass').read_bytes()
make();player();assert old==(OUT/'人物题记.ass').read_bytes()
print('titles verified')
for g,frame in [('origin',76),('empires',2284),('empires',2321),('empires',2351),('capital',4188),('capital',4215),('capital',4223),('capital',4832),('capital',4833),('capital',4837),('steppe',7330),('steppe',7395),('capital',5118),('capital',5136),('capital',5150),('capital',5165),('capital',5181),('capital',5200),('capital',5221),('steppe',6651),('steppe',6680),('origin',471),('origin',486),('origin',1001),('empires',1620),('empires',2778),('empires',2960),('capital',4594),('capital',4658),('capital',5174),('origin',12),('origin',45),('origin',61),('origin',78),('origin',94),('origin',139),('origin',350),('origin',431),('origin',672),('origin',1426),('empires',2074),('empires',2123),('capital',4271),('capital',5741),('steppe',5978),('steppe',6488),('steppe',6939),('empires',2755),('canal',3861),('capital',5035),('capital',5089),('steppe',6358),('tomorrow',8145),('tomorrow',8331),('tomorrow',8435)]:
 fn=engine(g);data=fn(frame)
 assert len(data)==1920*1080*(3 if g=='canal' else 4)
 if g=='canal':assert hashlib.sha256(data).hexdigest()==json.loads((BASE/'dive-reference.json').read_text())[str(frame-3674)]
 del fn
 print('ok',g,frame)
"""
subprocess.run([sys.executable,'-B','-X','utf8','-c',script],cwd=target/'work/长卷掠城',env=env,check=True)