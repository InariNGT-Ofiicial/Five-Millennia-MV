from pathlib import Path
import json
from statistics import median
from subprocess import run
from sys import executable

here = Path(__file__).resolve().parent
project = here.parents[1]
out = project / '方案'
out.mkdir(exist_ok=True)
def read(p):
    return p.read_text(encoding='utf-8')
index = json.loads(read(project / '素材/MV时间索引.json'))
starts = [cue['start_ms'] for cue in index['cues']]
end = index['duration_ms']
def at(line):
    return starts[line-1] if line else 0
assert len(starts) == 166 and median(y-x for x,y in zip(starts,starts[1:])) == 1550
parts = [(0,'墨起'), (19,'刻痕'), (47,'车辙'), (75,'分合'), (99,'金城'), (103,'落衣'), (135,'关门'), (147,'回响')]
acts = [dict(name=label,start_ms=at(line)) for line,label in parts]
pilots = [dict(name=k,start_ms=at(a),end_ms=at(b)) for k,a,b in [('上古',9,19),('唐末',99,103)]]
shots = []
for j,row in enumerate(read(here/'shots.psv').splitlines()):
    pos,title,kind,notes = row.split('|')
    ms = at(int(pos))
    shots.append(dict(id=f'S{j+1:02}', start_ms=ms, first_line=int(pos) or None,
                      name=title, technique=kind, direction=notes))
for i,shot in enumerate(shots):
    nxt = shots[i+1] if i+1<len(shots) else None
    shot['end_ms'] = nxt['start_ms'] if nxt else end
    shot['last_line'] = ((nxt['first_line']-1) or None) if nxt else len(starts)
    shot['act'] = next(a['name'] for a in reversed(acts) if a['start_ms'] <= shot['start_ms'])
    assert shot['start_ms'] < shot['end_ms']
assert len(shots)==47 and shots[0]['start_ms']==0
assert sum(p['end_ms']-p['start_ms'] for p in pilots)==35640
plan = dict(title=index['title'],artist=index['artist'],status='LRC 编排草案，待按成片音轨听校',
            standard=dict(width=1920,height=1080,fps=30),duration_ms=end,
            timebase='毫秒，起点计入，终点不计入。line 对应素材 TXT 的行号，从 1 起算。各动作段可连拍。',
            lyric_starts_ms=starts, history=index['section_markers'], acts=acts, pilots=pilots, segments=shots)
(out/'全曲分镜草案.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
template=here/'build_longform_html.py'
if template.is_file():run([executable, '-X','utf8',str(template),str(here/'制作提案.md'),str(here/'base.html')],check=True)
page=read(here/'base.html').replace('</style>',read(here/'style.css')+'\n</style>')
page=page.replace('<h1>上下五千年</h1>', '<header><span class="label">MV　/　导演手记　　　　01</span><h1>上下五千年</h1>')
page=page.replace('小少焱　／　音乐影像导演方案　　01</p>', '小少焱　　04:48.156　　16:9　　30 fps</p></header>')
widget=read(here/'score.html').replace('__DATA__',json.dumps(plan,ensure_ascii=False))
page=page.replace('<div id="score"></div>',widget)
page=page.replace('</article>','<a class="back" href="#score">↑　回到分镜时间轴</a></article>')
(out/'上下五千年·导演方案.html').write_text(page,encoding='utf-8')
print(f'{len(shots)} segments · {len(starts)} lines · {len(acts)} acts · {len(index["section_markers"])} markers')

