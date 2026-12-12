"""Music cues. Integer frame numbers are the single editing clock."""
import re,json,os
from pathlib import Path
import numpy as np
BASE=Path(__file__).resolve().parent
RATE=30
COUNT=8466
LRC = Path(os.environ.get('MV_LRC', BASE/'song.lrc')).expanduser()
def get_lyrics():
 if not LRC.exists() and 'MV_LRC' not in os.environ:
  times=json.loads((BASE/'cue-times.json').read_text('utf8'))
  return [(int(a)*60+float(b),'') for a,b in (t.split(':') for t in times)]
 rows=[]
 for line in LRC.read_text(encoding='utf-8-sig').splitlines():
  m=re.match(r'\[(\d+):(\d+\.\d+)\](.+)',line)
  if m:rows.append((60*int(m[1])+float(m[2]),m[3].strip()))
 if len(rows)!=166:raise ValueError(f'Expected 166 timed lyric lines in {LRC}, found {len(rows)}')
 return rows
LINES=get_lyrics()
# Time spans are adjacent half-open intervals. A shot is never re-timed on a chunk boundary.
GROUPS={
 'origin':[0,9.37,18.52,28.11,40.55,52.93],
 'empires':[52.93,65.29,77.77,90.06,103.85,116.38,122.48],
 'canal':[122.48,134.96],
 'capital':[134.96,147.42,155.25,166.14,178.49,187.54,196.88],
 'steppe':[196.88,204.50,210.88,217.13,223.22,229.40,235.62,241.73,248.10],
 'tomorrow':[248.10,254.06,260.33,266.48,272.69,279.55,COUNT/RATE]
}
PARTS=[]
for group,stops in GROUPS.items():
 for j,(a,b) in enumerate(zip(stops,stops[1:])):
  PARTS.append((group+str(j),group,round(a*RATE),round(b*RATE)))
assert sum(y-x for _,_,x,y in PARTS)==COUNT
assert all(w[3]==v[2] for w,v in zip(PARTS,PARTS[1:]))
def analyse(path):
 import soundfile as sf
 from scipy.signal import butter,sosfilt,find_peaks
 from scipy.ndimage import gaussian_filter1d
 x,sr=sf.read(path);assert sr==48000 and abs(len(x)/sr-288.109)<.035
 mono=x.mean(1).astype('f4')
 rms=lambda d:np.sqrt(np.mean(np.pad(d,(0,8644*1600-len(d))).reshape(8644,1600)**2,axis=1)+1e-9)
 bass=rms(sosfilt(butter(3,[34,156],fs=sr,btype='bandpass',output='sos'),mono))
 high=rms(sosfilt(butter(3,[2100,8200],fs=sr,btype='bandpass',output='sos'),mono))
 norm=lambda v:np.clip(v/(np.percentile(v,98.6)+1e-7),0,1.14)
 onset=.73*norm(np.diff(bass,prepend=0))+.27*norm(np.diff(high,prepend=0))
 hit=find_peaks(onset,distance=6,prominence=.16)[0]
 impulses=np.zeros(8644); impulses[hit]=onset[hit]
 beat=norm(gaussian_filter1d(impulses,1.17))
 song=np.arange(COUNT)
 accents=np.zeros(COUNT)
 for ts,line in LINES:
  centre=round(ts*RATE)
  best=centre-4+np.argmax(onset[centre-4:centre+4])
  accents=np.maximum(accents,np.exp(-((song-best)/2.35)**2))
 np.save(BASE/'pulses.npy',np.vstack([beat[:COUNT],accents,norm(rms(mono))[:COUNT]]).astype('f4'))
 print('Sample count',len(x),'accents',len(hit),'lyric cues',len(LINES))
if __name__=='__main__':
 import sys
 analyse(sys.argv[1])
