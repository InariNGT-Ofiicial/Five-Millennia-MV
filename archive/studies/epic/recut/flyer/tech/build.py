import base64,json,shutil,zipfile
from pathlib import Path
r=Path(__file__).parent
base=r.parent/'kit'
d=r/'kit'
d.mkdir(exist_ok=True)
shutil.copytree(base/'封面',d/'封面',dirs_exist_ok=True)
frames=['data:image/jpeg;base64,'+base64.b64encode((r/'frames'/f'{i}.jpg').read_bytes()).decode() for i in range(4827,4843)]
html=(r/'tmpl.html').read_text('utf8').replace('FRAME_BYTES',json.dumps(frames))
(d/'发布预览.html').write_text(html,encoding='utf8')
(d/'发布文案.txt').write_text((r/'doc.txt').read_text('utf8'),encoding='utf-8-sig')
name='上下五千年·发布包'
files=sorted(f for f in d.rglob('*') if f.is_file())
assert len(files)==8
with zipfile.ZipFile(r/(name+'.zip'),'w',zipfile.ZIP_DEFLATED,compresslevel=4) as z:
 for f in files:z.write(f,name+'/'+f.relative_to(d).as_posix())
with zipfile.ZipFile(r/(name+'.zip')) as z:
 assert z.testzip() is None and len(z.namelist())==8
 print(len(html),len(files),len(frames))
