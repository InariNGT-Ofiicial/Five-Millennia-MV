from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
work=Path('work/河洛入淮')
dest=Path('outputs/河洛入淮')
f=dest/'河洛入淮·源码与地形.zip'
inputs=[p for p in work.iterdir() if p.suffix in ('.py','.frag','.npz','.md','.ass','.m4a')]+[p for p in dest.iterdir() if p.suffix in ('.html','.jpg','.png')]
with ZipFile(f, 'w',compression=ZIP_DEFLATED,compresslevel=7) as z:
 for p in sorted(inputs):
  z.write(p,p.as_posix())
with ZipFile(f) as z:
 assert z.testzip()==None
 assert set(z.namelist())=={p.as_posix() for p in inputs}
 for p in inputs: assert z.read(p.as_posix())==p.read_bytes()
 print(len(z.namelist()),f.stat().st_size)
print(*sorted(p.name for p in dest.iterdir()),sep='\n')
