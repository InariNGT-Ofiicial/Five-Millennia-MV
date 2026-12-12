from pathlib import Path
import sys
sys.path.insert(0,str(Path.cwd()/'work/长卷重剪'))
from finish import *
import av
from itertools import chain
from fractions import Fraction
from time import monotonic
def video_part(src,dst,first,last,small):
    visible=first//30*30
    filt=f'trim=start_frame={first-visible}:end_frame={last-visible},setpts=PTS-STARTPTS'
    if small:filt+=',scale=960:540:flags=lanczos'
    else:filt+=f'+{first}*1000,ass=folios.ass,ass=full.ass,setpts=PTS-STARTPTS'
    run(['-xerror','-ss',visible//30,'-threads',4,'-i',src,'-an','-filter_threads',3,'-vf',filt,'-c:v','libx264','-preset','veryfast','-crf',23 if small else 16,'-threads',7 if small else 10,*(['-maxrate','2050k','-bufsize','4100k'] if small else []),'-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',dst],BASE)
def swap(dst,clip,first,last):
    fresh=dst.with_suffix('.next.mp4')
    with av.open(str(dst)) as movie, av.open(str(clip)) as part:
        s=movie.streams.video[0];v=part.streams.video[0];a=movie.streams.audio[0]
        assert v.codec_context.extradata==s.codec_context.extradata,(v.codec_context.extradata,s.codec_context.extradata)
        assert v.frames==last-first, (v.frames,last-first)
        assert v.time_base==s.time_base and s.average_rate==v.average_rate==30
        n=round(1/(30*v.time_base))
        newiter=(p for p in part.demux(v) if p.size)
        with av.open(str(fresh),'w',options={'movflags':'+faststart','video_track_timescale':str(v.time_base.denominator)}) as tmp:
            tmp.metadata['title']=TITLE
            vs=tmp.add_stream_from_template(s);other=tmp.add_stream_from_template(a)
            i=0
            for p in movie.demux():
                if not p.size:continue
                if p.stream==a:p.stream=other
                else:
                    assert p.stream==s
                    assert p.dts==(i-2)*n,(i,p.dts,n)
                    if i in (first,last):assert p.is_keyframe and p.pts==n*i
                    if first<=i<last:
                        assert n*first<=p.pts<n*last
                        p=next(newiter)
                        if i==first:assert p.is_keyframe
                        p.pts+=n*first;p.dts+=n*first
                        assert p.dts==(i-2)*n and n*first<=p.pts<n*last
                    p.stream=vs;i+=1
                tmp.mux(p)
            assert i==8466 and next(newiter,None) is None
    with av.open(str(fresh)) as check:
        assert check.streams.video[0].frames==8466
        assert check.streams.audio[0].duration==13545600,check.streams.audio[0].duration
    fresh.replace(dst)
    print('swap',dst.name,first,last,flush=True)

if __name__=='__main__':
    for key in sys.argv[1:]:
        if key=='clean':swap(clean,PIECES/'origin0.mp4',0,281)
        elif key in ('lyrics','review'):
            src,dst=(clean,mp4) if key=='lyrics' else (mp4,OUT/'全曲试看.mp4')
            new=TMP/('opening_'+key+'.mp4')
            with av.open(str(dst)) as movie:
                v=movie.streams.video[0]
                last=next(i for i,p in enumerate(movie.demux(v)) if i>280 and p.size and p.is_keyframe)
            print('Replacing',key,last,flush=True)
            video_part(src,new,0,last,key=='review')
            swap(dst,new,0,last)
