"""The 19 strokes of the title, hand drawn in pressure outlines. h, v, p and d are brush directions."""
from ink import *
from writing import rub,letters
from refrain import goldleaf,glint
# Up / down / five / thousand / year. A tip and a pooled return are drawn separately.
GLYPHS=[
[('v',[(-33,-144),(-11,-149,25,-127,25,-111),(6,-63,2,34,-3,92),(-35,101),(-31,42,-18,-93,-33,-122),(-52,-136)]),
 ('h',[(0,-24),(34,-48,70,-62,92,-62),(123,-45),(87,-27,22,-3,-12,-7)]),
 ('h',[(-179,125),(-159,112,-104,100,-76,86),(-108,92),(24,57,111,35,124,55),(152,80),(126,78),(137,86),(73,70,-38,106,-121,124),(-83,109)])],
[('h',[(-150,-53),(-130,-55,-5,-98,78,-115),(103,-122,139,-104,131,-91),(100,-85),(115,-82),(58,-87,-35,-46,-104,-31),(-137,-35)]),
 ('v',[(-29,-79),(1,-76,31,-61,29,-46),(12,-21,16,139,5,174),(-8,161),(-27,116,-15,4,-23,-41),(-44,-67)]),
 ('d',[(23,-21),(56,-17,119,-12,107,40),(74,29),(86,44),(34,6)])],
[('h',[(-132,-91),(-76,-100,39,-151,90,-147),(132,-125),(91,-119),(94,-115),(35,-115,-58,-74,-91,-63),(-127,-68)]),
 ('v',[(-47,-98),(-19,-99,14,-87,12,-72),(-16,18,-54,99,-87,130),(-91,116),(-72,44,-42,-49,-48,-70),(-66,-88)]),
 ('h',[(-128,18),(-73,4,18,-22,55,-41),(79,-52,122,-15,108,-4),(74,31,65,80,38,109),(25,105),(22,66,42,7,43,-3),(-3,11,-65,35,-87,45),(-118,37)]),
 ('h',[(-222,158),(-148,133,-47,104,78,81),(136,70,164,78,208,110),(165,106),(195,119),(75,91,-50,146,-161,168),(-123,151)])],
[('p',[(28,-142),(65,-132,89,-103,69,-97),(29,-80,-37,-51,-112,-44),(-78,-64),(-100,-57),(5,-111,24,-121,28,-142)]),
 ('h',[(-161,43),(-108,32,33,-19,105,-25),(136,-28,158,-7,156,3),(108,3),(129,9),(53,4,-46,40,-114,68),(-147,61)]),
 ('v',[(-27,-76),(-4,-76,34,-63,33,-48),(21,-20,21,157,-6,191),(-7,164),(-15,182),(-23,109,-7,-12,-17,-44),(-39,-67)])],
[('p',[(-34,-142),(-8,-133,11,-107,-3,-92),(-26,-64,-81,-26,-114,-17),(-97,-42),(-110,-35),(-74,-71,-41,-117,-34,-142)]),
 ('h',[(-64,-69),(-24,-74,38,-96,75,-98),(93,-92),(104,-78),(47,-72,4,-52,-48,-48)]),
 ('h',[(-66,-8),(-46,-16,60,-43,72,-40),(92,-31),(87,-21),(27,-14,-12,3,-59,14)]),
 ('v',[(-81,-19),(-38,-14),(-37,43),(-61,55)]),
 ('h',[(-146,59),(-61,43,57,8,114,4),(139,3,158,23,166,30),(132,27),(148,36),(35,31,-39,63,-109,84)]),
 ('v',[(5,-75),(24,-77,55,-68,53,-56),(42,-6,48,120,25,165),(5,145),(6,115,8,2,15,-39),(-1,-65)])]]
PLACES=[(236,498,.98,-.052),(496,468,.96,.019),(794,451,1.13,-.025),(1091,441,.96,-.05),(1366,432,.95,-.04)]
@lru_cache(None)
def edges(i,j):
 # Short ink breaks follow the actual curved contour of each letter.
 _,pts=GLYPHS[i][j];rec=cairo.Context(cairo.RecordingSurface(cairo.CONTENT_ALPHA,None))
 path(rec,pts);rec.close_path();rec.set_tolerance(.36)
 ls=[p for k,p in rec.copy_path_flat() if k in (0,1)]
 rng=random.Random(i*111+j)
 grain=[]
 for a,b in zip(ls,ls[1:]):
  for k in range(int(hypot(b[0]-a[0],b[1]-a[1])*.11)):
   x,y=vec(a,b,rng.random());x+=rng.uniform(-2.95,2.95);y+=rng.uniform(-3,3)
   grain.append((x,y,rng.uniform(.43,2.65),rng.uniform(-.4,.3)))
 return grain
def put(c,t,i,layer):
 x,y,z,a=PLACES[i];n=t*30;age=n-(50.65,52.11,51.65,53.27,54.27)[i]
 if age<=0:return
 travel=1-S(age,0,6.7);slam=bell(age-6.2,1.45)
 fold=S(n,89.1,94.31)
 with at(c,x-195*travel+(i-2)*222*fold,y+(151 if i%2 else -197)*travel-68*fold,
         z*(1+.42*travel+.055*slam+.56*fold),a-.12*travel+.048*(i-2)*fold):
  c.transform(cairo.Matrix(.942 if i==2 else .925,0,-.09,1,0,0))
  for j,(axis,pts) in enumerate(GLYPHS[i]):
   q=lin(age-j*(.61 if i!=4 else .46),0,3.34 if i!=2 else 4.15)
   if not q:continue
   with at(c):
    if q<1:
     path(c,pts)
     l,b,r,d=c.path_extents();c.new_path()
     if axis=='v':
      c.rectangle(-300,b-22,600,(d-b+44)*q)
     elif axis=='p':
      c.rectangle(r+20-(r-l+42)*q,-300,520,600)
     else:c.rectangle(l-21,-300,(r-l+42)*q,600)
     c.set_fill_rule(cairo.FILL_RULE_WINDING)
     c.clip()
    if layer==0:
     with at(c,3,14):line(c,'070f12',24,pts+[pts[0]],.82);poly(c,'080f12',pts)
     with at(c,0,6):line(c,'862313',9,pts+[pts[0]]);poly(c,'a2290f',pts)
     line(c,'ff8b2e',5,pts+[pts[0]])
     continue
    paint=grad(-71,-134,9,165,'ffb438','fff6c1','ffdc7e','e08b23','fff3af')
    poly(c,paint,pts)
    for xx,yy,l,a in edges(i,j):
     if axis=='v':stroke(c,'ffeb9d',(xx,yy),(xx+l*a,yy+4*l),.58*l,0,.79)
     else:stroke(c,'ffd169',(xx,yy),(xx+5*l,yy+(a-.25)*l),.59*l,0,.87)
    path(c,pts);c.close_path();c.clip()
    for m in range(0,len(edges(i,j)),5):
     x0,y0,d,_=edges(i,j)[m]
     stroke(c,'561e10',(x0,y0),(x0+1,y0+19*d) if axis=='v' else (x0+22*d,y0-5*d),1.5*d,0,.78)
    # Light grazes the raised gold inlay, moving across all five characters on one clock.
    rng=random.Random(451+i*8+j)
    for k in range(97):
     xx=rng.uniform(-165,160);yy=rng.uniform(-149,162);d=rng.uniform(5,51)
     stroke(c,('fffcb4','9d4218','f49527')[k%3],(xx,yy),
            (xx-d*.04,yy+d) if axis=='v' else (xx+d,yy-d*.28),rng.uniform(1,4.5),0,.48)
    sweep=-360+(n-69)*139-x
    for a,w in [(.17,142),(.62,54)]:
     poly(c,'fffddd',[(sweep-w,-245),(sweep+w,-245),(sweep-162+w,245),(sweep-162-w,245)],a)
    if q<1:box(c,'fffee5',-300,-300,600,600,.61*(1-q))

def brush_wind(c,n):
 # The golden whisker extends into a brush tip that grazes the bottoms of the characters.
 u=lin(n,49.8,61.8);end=lin(n,57.8,71.5)
 if end>=1 or u<=0:return
 def point(v):
  return -185+2030*v,572+97*sin(v*4.15)-43*cos(v*6.6)-74*(v-.5)
 r=random.Random(614)
 for j in range(43):
  a=r.uniform(-27,28);b=r.uniform(-14,24)
  pts=[]
  for m in range(33):
   k=m/32;v=L(end,u,k);x,y=point(v)
   pts.append((x,y+sin(7*v)*a+b*(1-k)))
  line(c,('cf3813','f39b27','ffdd76','fff4bc')[j%4],r.uniform(1,4.9),pts,(.32+.56*(1-u))*(1-end))
 for m in range(93):
  q=u-r.random()*.36
  if q<0:continue
  x,y=point(q);d=(u-q)*3
  yy=y+r.uniform(-112,127)*d
  stroke(c,('ed6116','ffcf56','fff8ca')[m%3],(x,yy),(x-r.uniform(2,55),yy+r.uniform(-16,22)),r.uniform(1,9),0,(1-end)*(1-d*.82))
 if u<1:glint(c,*point(u),119,'ffffcd')
def seam(t):
 a=S(t,2.685,2.946)
 return [(808+(.4+a)*(-25*cos(j*7)+15*sin(11*j)), -42+54*j) for j in range(20)]
def chisel(c,t):
 n=30*t
 if n<49:return
 dim=S(n,50,58)
 with at(c):
  c.push_group()
  band=cairo.LinearGradient(0,197,0,903)
  for frac,strength in [(0,0),(.24,.38),(.72,.53),(1,.11)]:band.add_color_stop_rgba(frac,.018,.03,.05,strength)
  box(c,band,-126,175,2000,921)
  for i in range(4):
   with at(c,787,492,1,-.07,.275+.049*i):
    shade=cairo.RadialGradient(0,0,490,0,0,985)
    shade.add_color_stop_rgba(0,.028,.033,.047,.29);shade.add_color_stop_rgba(1,.035,.035,.04,0)
    box(c,shade,-996,-996,2012,2012)
  c.pop_group_to_source();c.paint_with_alpha(dim)
 # Expanding crest and fragments are behind the inscription.
 u=lin(n,54,71);a=1-S(n,58,69)
 if 0<u<1:
  for j in range(3):
   with at(c,798,459,1,-.079,.54):
    c.arc(0,0,(1270-54*j)*u**.78,0,TAU)
    tint(c,('f95613','ffcc59','ffe2a2')[j],a*(.71-.09*j))
    c.set_line_width((27,6,2)[j]*(1-u)+.1);c.stroke()
 goldleaf(c,n,55,399,1.37,50)
 brush_wind(c,n)
 if n>53:
  r=random.Random(94)
  for j in range(125):
   theta=r.uniform(-pi,pi);s=r.uniform(377,1650)
   d=(n-54)*.08
   if d<0:continue
   x=800+cos(theta)*(91+s*d);y=451+sin(theta)*(53+s*.48*d)
   stroke(c,'ffe78f' if j%3 else 'eb7227',(x,y),(x-217*cos(theta),y-92*sin(theta)),1.3+j%6,0,.85*(1-S(n,57,67)))
 if n<94.4:
  c.push_group()
  for layer in [0,1]:
   for i in (0,1,3,4,2):put(c,t,i,layer)
  art=c.pop_group()
  dist=295*S(n,88,95.6)
  for k in (-1,1):
   with at(c,k*dist,0):
    path(c,seam(t)+[(805+k*1350,1100),(805+k*1350,-90)])
    c.close_path();c.clip();c.set_source(art);c.paint_with_alpha(1-S(n,90,94.5))
 if 66<n<92:
  k=S(n,66,69.8);q=S(n,88,92)
  with at(c,807,723,1+.82*(1-k)-.09*bell(n-70,1.01),-.035):
   for side in (-1,1):
    with at(c,0,0,side,0,1):
     for i in range(3):
      stroke(c,'ffa432',(154,1+5*i),(162+(430-i*134)*k,-8+4*i),2.4,0,k*(1-q))
   c.push_group()
   rub(c,-134,-48,268,96,'c82b12',1,12)
   line(c,'ffbd64',2,[(-127,-41),(127,-41),(127,41),(-127,41),(-127,-41)])
   letters(c,'小少焱',0,0,66,'fff4c2',1,space=1.18)
   c.pop_group_to_source();c.paint_with_alpha(k*(1-q))
  if 69<n<80:
   for j in range(58):
    a=j*2.4;l=lin(n,69,80)
    x=807+(142+117*l)*cos(a);y=723+(46+83*l)*sin(a)
    stroke(c,R if j%2 else Y,(x,y),(x-21*cos(a),y-12*sin(a)),1+j%7,0,1-l)
 if 71<n<85:
  for i,(x,y,z,a) in enumerate(PLACES):
   r=bell(n-72.5-i*2.35,1.06)
   if r>.02:glint(c,x+37,y-84,6+132*r,'ffffdd')

def title_svg(target):
 # Independent groups and stroke paths keep the face editable in a vector editor.
 data=['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 240 1600 470" width="1600" height="470" stroke-linejoin="round">',
       '<title>上下五千年 · 片名分笔稿</title>',
       '<defs><linearGradient id="gold" gradientUnits="userSpaceOnUse" x1="-71" y1="-134" x2="9" y2="165">']
 for i,color in enumerate(('ffb438','fff6c1','ffdc7e','e08b23','fff3af')):
  data.append(f'<stop offset="{i/4}" stop-color="#{color}"/>')
 data.append('</linearGradient><g id="lettering">')
 for i,(ch,(x,y,z,angle)) in enumerate(zip('上下五千年',PLACES)):
  data.append(f'<g id="glyph{i+1}" transform="translate({x} {y}) rotate({angle*180/pi:.6f}) scale({z}) matrix({.942 if i==2 else .925} 0 -.09 1 0 0)"><title>{ch}</title>')
  for j,(_,pts) in enumerate(GLYPHS[i]):
   curve=' '.join(('M' if not k else 'C' if len(pt)>2 else 'L')+' '.join(map(str,pt)) for k,pt in enumerate(pts))+' Z'
   data.append(f'<path id="s{i+1}_{j+1}" d="{curve}"/>')
  data.append('</g>')
 data.extend(['</g></defs>','<use xlink:href="#lettering" transform="translate(0 7)" fill="#9f2b13" stroke="#7d1a0e" stroke-width="6"/>',
              '<use xlink:href="#lettering" fill="url(#gold)" stroke="#ff942f" stroke-width="2"/>','</svg>'])
 target.write_text('\n'.join(data),encoding='utf8')
