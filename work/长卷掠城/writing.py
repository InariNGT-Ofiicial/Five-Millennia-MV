"""Local type outlines rendered by Cairo. No external still plates."""
from ink import *
from fontTools.ttLib import TTFont
from fontTools.pens.cairoPen import CairoPen
FACES=['C:/Windows/Fonts/STXINGKA.TTF','C:/Windows/Fonts/simkai.ttf','C:/Windows/Fonts/STKAITI.TTF','C:/Windows/Fonts/times.ttf']
@lru_cache(None)
def face(i):
 f=TTFont(FACES[i])
 return f.getBestCmap(),f.getGlyphSet(),f['head'].unitsPerEm
@lru_cache(None)
def glyph(ch,style):
 cmap,gs,em=face(style)
 if ord(ch) not in cmap:
  if style!=1:return glyph(ch,1)
  raise ValueError(ch)
 canvas=cairo.RecordingSurface(cairo.CONTENT_ALPHA,None)
 c=cairo.Context(canvas);g=gs[cmap[ord(ch)]];g.draw(CairoPen(gs,c))
 x0,y0,x1,y1=c.path_extents()
 return c.copy_path(),em,(x0+x1)/2,(y0+y1)/2
def letters(c,word,x,y,size,col=W,font=0,dx=0,angle=0,space=.98,op=1,edge=0,vertical=False):
 # x and y are the optical centre of the whole block
 with at(c,x,y,1,angle):
  for j,ch in enumerate(word):
   if ch==' ':continue
   shape,em,cx,cy=glyph(ch,font)
   w=(j-(len(word)-1)/2)*size*space
   with at(c,dx if vertical else w,w if vertical else 0,size/em,0,-size/em):
    c.translate(-cx,-cy);c.new_path();c.append_path(shape)
    if edge:
     tint(c,'09161b',.86*op);c.set_line_width(edge*em/size);c.stroke_preserve()
    fill(c,col,op)
def rub(c,x,y,w,h,col,op=.94,seed=33):
 r=random.Random(seed)
 p=[]
 for i in range(2):
  p.extend((x+w*(i+j*(1-2*i)/47)+r.uniform(-1.5,1.5),y+h*i+r.uniform(-1.6,1.6)) for j in range(48))
 poly(c,col,p,op)
def stamp(c,text,x,y,s,op=1):
 w=s*1.29;h=s*(len(text)+.45)
 rub(c,x-w/2,y-h/2,w,h,'a72819',op)
 line(c,Y,1.3,[(x-w/2+3,y-h/2+3),(x+w/2-3,y-h/2+3),(x+w/2-3,y+h/2-3),(x-w/2+3,y+h/2-3),(x-w/2+3,y-h/2+3)],op*.77)
 letters(c,text,x,y,s*.91,'ffe8bb',1,op=op,vertical=True,space=1.03)
def inscription(c,dynasty,word,year,x,y,op=1):
 with at(c,x,y):
  haze=cairo.RadialGradient(0,50,10,0,50,216)
  haze.add_color_stop_rgba(0,.03,.071,.085,.87*op);haze.add_color_stop_rgba(1,.02,.04,.04,0)
  box(c,haze,-235,-184,470,467)
  stamp(c,dynasty,-73,13,33,op)
  letters(c,word,3,72 if len(word)==3 else 48,78,'ffe6ac',0,op=op,edge=3.6,space=.95,vertical=True)
  if year:
   yy=144 if len(word)==2 else 204
   stroke(c,'f0bf75',(-92,yy-24),(71,yy-24),2,0,op)
   letters(c,year,-12,yy+1,31,'ffe8b6',3,space=.55,op=op,edge=2.7)
