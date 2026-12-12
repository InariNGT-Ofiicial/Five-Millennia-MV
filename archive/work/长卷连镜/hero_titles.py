"""A typeset, separable editorial layer. Coordinates refer to the original 1080p composition."""
from hero_book import *
from writing import glyph
import cairo
from functools import lru_cache
HEADER=(HOME/'canal.ass').read_text('utf-8-sig').split('Dialogue:')[0]
def clock(t):
 n=round(t*100)
 return f'{n//360000}:{n//6000%60:02}:{n//100%60:02}.{n%100:02}'
@lru_cache(None)
def word(ch,font,height):
 p,em,cx,cy=glyph(ch,font);parts=[]
 for k,y in p:
  if k==cairo.PATH_CLOSE_PATH:continue
  cmd={cairo.PATH_MOVE_TO:'m',cairo.PATH_LINE_TO:'l',cairo.PATH_CURVE_TO:'b'}[k]
  parts.append(cmd+' '+' '.join(str(round(4*height*((v-cx if j%2==0 else cy-v)/em+.55))) for j,v in enumerate(y)))
 return ' '.join(parts)
# The coordinates below refer to the name's optical centre inside the mise en scène.
PLACEMENT={'L':(182,801),'R':(1738,801),'TL':(184,136),'TR':(1736,136),
 'SHU':(500,109),'WEI':(1032,109),'WU':(1564,109),'HC':(167,631)}
ADJUST={'炎黄':(265,134),'尧舜':(1724,789),'刘邦':(966,681),'刘彻':(205,897),'老子':(451,809),'孔子':(1469,809),
 '仓颉':(1449,881),'武则天':(229,897),'姜尚':(229,147),'张骞':(190,922),'项羽':(402,898),'朱元璋':(386,836),
 '精卫':(1726,764),'大禹':(1724,780),'周幽王':(175,800)}
def entry(s,num):
 x,y=ADJUST.get(s.key,PLACEMENT[s.pos])
 size=71 if s.pos=='HC' else 59 if len(s.name)>3 else 63
 adv=[size*(.38 if ch=='·' else .95) for ch in s.name]
 cursor=-sum(adv)/2
 lines=[]
 # One glyph per event. No plate, seals or ornament, just a thin ink edge.
 for ch,w in zip(s.name,adv):
  h=size if ch!='·' else size*.60
  u=cursor+w/2
  xx=round(x+u-.55*h)
  yy=round(y-.55*h)
  style=rf'{{\an7\p3\pos({xx},{yy})\shad0\bord2.3\3c&H13100A&\3a&H39&\1c&HB9E5FC&\1a&H08&\blur0.52\fad(112,141)}}'
  lines.append(f'Dialogue: 1,{clock(s.a)},{clock(s.b)},Vocal,{s.name},0,0,0,,{style}{word(ch,0,h)}')
  cursor+=w
 return lines
def make():
 lines=[]
 for i,s in enumerate(STORIES):lines+=entry(s,i)
 track=HEADER+'\n'.join(lines)+'\n'
 for p in [HOME/'heroes.ass',OUT/'人物题记.ass']:p.write_text(track,encoding='utf-8-sig')
 print(len(export()),'entries /',len(lines),'glyphs')
if __name__=='__main__':make()
