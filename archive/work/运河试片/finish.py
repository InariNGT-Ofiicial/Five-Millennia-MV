from plates import *
from scipy.signal import fftconvolve, butter,sosfilt
import soundfile as sf
import subprocess, shutil, sys
M=Path(os.environ.get('MEDIA_BIN','tools/ffmpeg/bin'))
lines=(BASE/'歌词节选.txt').read_text(encoding='utf8').splitlines()
# Eight line entrances after listening to the actual performance. Impact words stay in the line.
enter=[122.525,123.855,125.505,127.064,128.655,130.183,131.716,133.295,135.082]
acc=[(0,4),(1,3),(3,7),(5,7),(3,5),(1,3),(1,5),(5,7)]
def ass_clock(t):
 n=round((t-START)*100)
 return f'0:00:{n//100:02d}.{n%100:02d}'
head="""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Vocal,FZXiaoBiaoSong-B05S,64,&H00F0F7FF,&H00F0F7FF,&H400F1012,&H5405070A,0,0,0,0,100,100,6,0,1,1.5,2,5,20,20,20,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
for i,s in enumerate(lines):
 a,b=acc[i]
 phrase=s[:a]+r'{\1c&H9BD9FF&\fs73}'+s[a:b]+r'{\1c&HF0F7FF&\fs64}'+s[b:]
 tag=r'{\an5\move(960,940,960,924,0,170)\blur0.35\fad(59,55)}'
 t1,t2=ass_clock(enter[i]),ass_clock(enter[i+1]-.012)
 dark=r'{\an5\move(960,944,960,928,0,170)\blur10\1a&HFF&\3a&H45&\bord8\shad0\fad(59,55)}'
 head+=f'Dialogue: 0,{t1},{t2},Vocal,,0,0,0,,{dark}{phrase}\n'
 head+=f'Dialogue: 1,{t1},{t2},Vocal,,0,0,0,,{tag}{phrase}\n'
(BASE/'canal.ass').write_text(head,encoding='utf-8-sig')
pcm,sr=sf.read(BASE/'原歌节选120-137.wav')
assert sr==48000 and len(pcm)==17*sr
y=pcm[round((START-120)*sr):round((END-120)*sr)].copy()
tail=np.zeros((round(COUNT/FPS*sr),2))
# Use the last sung note to let the cut die away. No new percussion or replacement voice.
fade=round(.045*sr);y[-fade:]*=np.cos(np.linspace(0,np.pi/2,fade))[:,None]**2
y[:540]*=np.sin(np.linspace(0,np.pi/2,540))[:,None]**2
tail[:len(y)]=y
rng=np.random.default_rng(726)
for j in (0,1):
 dry=y[-round(.26*sr):,j].copy()
 dry*=np.linspace(0,1,len(dry))**1.8
 tt=np.arange(round(.61*sr))/sr
 ir=np.exp(-tt*9.5)*rng.standard_normal(tt.shape)
 ir[:700]=0
 ir=sosfilt(butter(2,[190,7000],fs=sr,btype='bandpass',output='sos'),ir)
 ir*=.41/np.linalg.norm(ir)
 wet=fftconvolve(dry,ir)
 cut=len(y)-len(dry)
 tail[cut:,j]+=wet[:len(tail)-cut]
tail[-4800:]*=np.linspace(1,0,4800)[:,None]
tail*=.905/max(np.abs(tail).max(),.98)
sf.write(CACHE/'clip.wav',tail,sr,'PCM_24')
command=[str(M/'ffmpeg.exe'),'-hide_banner','-y','-nostats','-i',str(CACHE/'picture.mkv'),'-i',str(CACHE/'clip.wav')]
for idx,name in enumerate(['运河·原唱样片','运河·无字幕版']):
 if 'only' in sys.argv and idx:continue
 fil='ass=canal.ass,' if idx==0 else ''
 path=OUT/(name+'.mp4')
 cmd=command+['-vf',fil+'format=yuv420p','-map','0:v','-map','1:a','-c:v','libx264','-crf','16','-threads','6','-preset','fast','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-metadata','title=上下五千年 · 运河 / MV 样片','-movflags','+faststart',str(CACHE/(name+'.mp4'))]
 p=subprocess.run(cmd,cwd=BASE,capture_output=True)
 for l in p.stderr.decode(errors='replace').splitlines():
  if 'fontselect' in l or 'not found' in l:print(l[:190])
 if p.returncode:raise RuntimeError(p.stderr.decode(errors='replace')[-640:])
 if shutil.disk_usage(OUT).free>65000000:
  shutil.copyfile(CACHE/(name+'.mp4'),path)
  print(path,path.stat().st_size)
 else: print('Use C output',CACHE/name)
