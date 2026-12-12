"""Check the exported films against the performances and the source time line."""
from finish import *
import av
from scipy.signal import correlate
def sound(fn):
 args=[FF,'-v','error','-i',fn,'-map','0:a:0','-ac',1,'-ar',12000,'-f','f32le','pipe:1']
 return np.frombuffer(subprocess.check_output(list(map(str,args))),dtype='<f4')
def stats(fn,ref):
 with av.open(str(fn)) as video:
  v=video.streams.video[0];a=video.streams.audio[0]
  times=[];ha=hashlib.sha256()
  for p in video.demux():
   if p.size==0:continue
   if p.stream==v:times.append(p.pts)
   elif p.stream==a:ha.update(bytes(p))
  vd=float(v.duration*v.time_base);ad=float(a.duration*a.time_base)
  assert len(times)==COUNT and v.average_rate==30 and all(t*v.time_base*30==i for i,t in enumerate(sorted(times)))
  assert (v.width,v.height)==((960,540) if fn.name=='全曲试看.mp4' else (1920,1080))
  assert a.sample_rate==48000 and a.channels==2 and v.format.name=='yuv420p' and abs(ad-vd)<.022
  record=dict(video=fn.name,frames=len(times),fps=30,pixels=[v.width,v.height],video_seconds=round(vd,6),audio_seconds=round(ad,6),audio_hash=ha.hexdigest(),bytes=fn.stat().st_size)
 if ref is not None:
  samples=sound(fn);result=[]
  for x in (3,52,95,122,166,214,247,271):
   s=x*12000;e=s+120000
   before=ref[s:e];now=samples[s-2400:e+2400]
   lag=int(np.argmax(correlate(now,before,'valid',method='fft'))-2400)
   corr=float(np.corrcoef(before,samples[s+lag:e+lag])[0,1])
   assert abs(lag)<=2 and corr>.975,(fn,x,lag,corr)
   result.append(dict(time=x,delay_samples_at_12k=lag,correlation=round(corr,6)))
  record['windows']=result
 print(fn.name,len(times),'frames',round(vd,6),round(ad,6),'audio',ha.hexdigest()[:9],flush=True)
 return record

def check(only):
 original=Path(os.environ.get('MV_SONG',AUDIO))
 ref=sound(original) if original.exists() else None
 details={}
 cleanmeta=TMP/'clean_audio_check.json'
 if only=='updated' and cleanmeta.exists():
  details['clean']=json.loads(cleanmeta.read_text())
 else:
  details['clean']=stats(clean,ref)
  cleanmeta.write_text(json.dumps(details['clean']))
 if only=='clean':
  print(details['clean']);return
 details['captioned']=stats(mp4,None)
 assert details['clean']['audio_hash']==details['captioned']['audio_hash']
 details['screener']=stats(OUT/'全曲试看.mp4',ref)
 lines=(OUT/'山河长卷·可编辑字幕.ass').read_text('utf-8-sig').splitlines()
 plain=[i for i in lines if i.startswith('Dialogue: 1,')]
 assert len(plain)==len(LINES)==166
 prev=0
 def ms(t):
  h,m,s=t.split(':')
  return 3600*int(h)+60*int(m)+float(s)
 for j,(line,(_,txt)) in enumerate(zip(plain,LINES)):
  fields=line.split(',',9)
  start,end=ms(fields[1]),ms(fields[2])
  assert start>=prev and end>start and end<COUNT/30
  prev=end
  assert re.sub(r'{[^{}]+}','',fields[-1])==txt.replace('战了在','站在了').replace('上勾','上钩')
 details['lyric_cues']=len(plain)
 from hero_book import STORIES
 from hero_titles import entry
 names=(OUT/'人物题记.ass').read_text('utf-8-sig').splitlines()
 actual=[r for r in names if r.startswith('Dialogue:')]
 expected=[r for i,s in enumerate(STORIES) for r in entry(s,i)]
 assert actual==expected and all(0<s.a<s.b<COUNT/30 for s in STORIES)
 assert len(actual)==sum(len(s.name) for s in STORIES)
 assert all('生卒' not in w and 'badge' not in w and '年卒' not in w for w in [(OUT/'分章试映.html').read_text('utf8'),(OUT/'人物索引.md').read_text('utf8')])
 details.update(story_cues=len(STORIES),glyphs=len(actual))
 print('name cues',len(STORIES),'glyphs',len(actual))
 if (PIECES/'canal0.json').exists():
  checks=[row for group in {v[1] for v in PARTS} for row in json.loads((TMP/(group+'-check.json')).read_text())]
  assert sorted(row[0] for row in checks)==sorted(row[0] for row in PARTS)
  assert all(row[1]==3 and not row[2] for row in checks)
  assert not json.loads((PIECES/'canal0.json').read_text())['original_dive_difference']
  details['cold_frame_checks']=sum(row[1] for row in checks)
  details['original_dive_matches']=len(json.loads((BASE/'dive-reference.json').read_text()))
 (BASE/'verification.json').write_text(json.dumps(details,indent=2,ensure_ascii=False),encoding='utf8')
 print('PASS',len(plain),'cues')
if __name__=='__main__':check(sys.argv[1] if len(sys.argv)>1 else '')
