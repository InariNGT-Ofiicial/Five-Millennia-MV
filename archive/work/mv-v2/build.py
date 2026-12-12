"""Build the second director's treatment from the frozen LRC time map and the first cut plan."""
from pathlib import Path
import json,base64
from collections import Counter
here=Path(__file__).resolve().parent
root=here.parents[1]
src=here.parent/'mv-plan'
out=root/'方案/人物与山河'
def read(file):return file.read_text(encoding='utf-8')
def stamp(t):return f'{t//60000:02}:{t//1000%60:02}.{t%1000:03}'
def pic(name):
    return 'data:image/png;base64,'+base64.b64encode((out/name).read_bytes()).decode()
plan=json.loads(read(root/'方案/全曲分镜草案.json'))
rows=plan['segments']
times=plan['lyric_starts_ms']
def part(line,title,picture):
    return dict(line=line,start_ms=times[line-1],title=title,picture=picture)
focus=[
    part(43,'勾践 · 忍','从粗衣和失眠的脸认出他现在的处境。微小的悬胆停在视线前方，他的眼睛却已经越过它，看向门外。'),
    part(44,'商鞅 · 信','木已搬完，百姓还不肯走。装着赏钱的布袋落进搬木人掌心，他抬眼笑了，身后的人跟着探出头。'),
    part(45,'蔺相如 · 担当','留出一明一暗两条路。随从带璧向光里去，蔺相如空着手，仍在殿内面对众人。'),
    part(46,'屈原 · 孤直','从宫柱间的逼仄切到江天。逆风使衣带全往一侧，他独自面向另一侧。月光落在脸上，身后再无人。')
]
falls={
    2:('天地初分','裂开的云层','盘古双臂之间','河滩上的第一群人','看见天地之间有了人的位置。'),
    14:('秦一统','群山与道路','关口与车辙','同轨的车轮','把抽象的统一放在普通车夫脚下。'),
    23:('运河','俯视云下的一线金光','楼船、纤道与队列','纤夫肩头的麻绳','尺度从千里缩到一寸。让观众先惊叹，再感到重量。'),
    30:('长安','厚云盖住全城','屋脊间的一条金线','完整的金色城廓','所有人仰头之后，让整句留给这座城。下句才回到人。')
}
canal=[
    part(83,'云端','第一眼只认出一道光。缓缓下落，云缝才让出河道。'),
    part(84,'船队','沿同一条斜线靠近楼船。隔帘的人影、案上书卷一掠而过，视线转到岸边。'),
    part(85,'肩头','沿河面的一道反光切到麻绳的亮边。绳结一紧，先前的辽阔第一次有了重量。'),
    part(86,'余势','停在纤夫眼里。他向前挪一步，后面的人跟着迈出，楼船的影子随后才动。')
]
changan=[part(99,'等','先给黄巢的目光，让观众等一朵花。'),
         part(100,'开','第一朵花开，巷口第二个人也看见。'),
         part(101,'仰','全街的人陆续抬头。镜头仍低于屋檐，藏住答案。'),
         part(102,'落','镜头忽然越过云顶向下。金色铺满街坊，停在整座城。到宋段第一句才切黄袍。')]
crowd={7,11,22,29,38,43,44}
studio={1,42,45,46,47}
script=read(here/'导演分镜.psv').splitlines()
assert len(script)==len(rows)==47
for j,(s,text) in enumerate(zip(rows,script),1):
    ident,title,protagonist,setting,setup,turn,result=text.split('|')
    assert s['id']=='S'+ident and int(ident)==j and all((title,protagonist,setting,setup,turn,result))
    mode='高天垂落' if j in falls else '众生' if j in crowd else '当代舞台' if j in studio else '人物'
    s.update(name=title,protagonist=protagonist,setting=setting,setup=setup,turn=turn,result=result,
             mode=mode,direction=setup+turn+result)
    if j in falls:
        _,top,mid,land,idea=falls[j]
        s['descent']=dict(top=top,passage=mid,landing=land,intent=idea)
    if j==13:s.update(subshots=focus,technique='人物组画与场景切换')
    if j==23:s.update(subshots=canal,technique='三维运河与人物近景')
    if j==30:s.update(technique='城市三维与金色扩散')
    if j in (11,20,33):s['technique']='人物绘景与空间光影'
plan.update(version=2,status='静态构图与文字分镜。时间取自原速版 LRC，实际重音待音轨校准。',
            principle='人物与意境共同叙事。大事件可以由山河全景独立承担。',
            kinds=dict(Counter(s['mode'] for s in rows)),
            studies={'先秦四句':focus,'运河':canal,'长安':changan},
            stills={'先秦四人':'先秦四人·布袋版.png','运河':'运河三景.png'})
for group,last in [(focus,47),(canal,87),(changan,103)]:
    for i,t in enumerate(group):
        t['end_ms']=group[i+1]['start_ms'] if i<len(group)-1 else times[last-1]
assert all(x['end_ms']==y['start_ms'] for x,y in zip(rows,rows[1:]))
assert [i for s in rows[1:] for i in range(s['first_line'],s['last_line']+1)]==list(range(1,167))
assert all(s['start_ms']==times[s['first_line']-1] for s in rows[1:])
(out/'人物与山河·分镜表.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2),encoding='utf-8')
def strip(group):
    return ''.join(f'<div><time>{stamp(f["start_ms"])}</time><h3>{f["title"]}</h3><p>{f["picture"]}</p></div>' for f in group)
timeline=read(src/'score.html')
timeline=timeline.replace('上古选段','先秦四人').replace('唐末选段','运河').replace('data.pilots[0].start_ms','rows[12].start_ms').replace('data.pilots[1].start_ms','rows[22].start_ms')
timeline=timeline.replace("s.act==='回响'?'当代':age?.label||'序幕', s.technique","s.mode")
timeline=timeline.replace('<div id="notes"></div>','<div id="people"></div><div id="notes"></div>')
timeline=timeline.replace("$('notes').textContent=s.direction;", """$('people').textContent=s.protagonist+'　／　'+s.setting;
   $('notes').textContent=s.direction;""")
timeline=timeline.replace('go(0);',"""go(rows[12].start_ms);
 document.addEventListener('click',event=>{
   const el=event.target.closest('[data-s]'); if(!el) return;
   go(rows[Number(el.dataset.s)-1].start_ms); $('score').scrollIntoView({block:'start'});
 });""")
timeline=timeline.replace('__DATA__',json.dumps(plan,ensure_ascii=False))
full=''
for i,s in enumerate(rows,1):
    full+=f'''<details><summary><time>{stamp(s["start_ms"])}</time><b>{s["name"]}</b><span>{s["protagonist"]}</span></summary>
    <div class="detail"><p>{s["mode"]}　／　{s["setting"]}</p><p>{s["setup"]}<strong>{s["turn"]}</strong>{s["result"]}</p><button data-s="{i}">定位到 {s["id"]}</button></div></details>'''
fall_list=''.join(f'<li><time>{stamp(rows[k-1]["start_ms"])}</time><button data-s="{k}">{v[0]}</button><div><b>{"　→　".join(v[1:4])}</b><p>{v[4]}</p></div></li>' for k,v in falls.items())
page=read(here/'book.html')
for a,b in {'CSS':read(src/'style.css'),'TIMELINE':timeline,'PEOPLE':strip(focus),'RIVER':strip(canal),
            'CITY':strip(changan),'DESCENTS':fall_list,'ALL':full,'HERO':pic('先秦四人·布袋版.png'),'WATER':pic('运河三景.png')}.items():
    page=page.replace('__'+a+'__',b)
(out/'上下五千年·人物与山河.html').write_text(page,encoding='utf-8')
print(plan['kinds'],len(page))
