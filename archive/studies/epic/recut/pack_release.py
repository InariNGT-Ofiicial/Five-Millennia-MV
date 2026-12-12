from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
p=Path(__file__).parent/'flyer'
d=p/'kit'
name='上下五千年·发布包'
items=sorted(f for f in d.rglob('*') if f.is_file())
assert len(items)==8 and sum(f.suffix=='.jpg' for f in items)==6
with ZipFile(p/(name+'.zip'),'w',ZIP_DEFLATED,compresslevel=4) as z:
 for f in items:z.write(f,name+'/'+f.relative_to(d).as_posix())
with ZipFile(p/(name+'.zip')) as z:
 assert z.testzip() is None and len(z.namelist())==8
 print(z.namelist())
