"""The last lights of the city. Match the last falling leaf to the Beijing map reference."""
from ink import *
from refrain import glint

def headlight(c,x,y,r,op,col='eb731f'):
 if op<.006:return
 g=cairo.RadialGradient(x,y,.001,x,y,r)
 for s,a in [(0,.93),(.23,.52),(.5,.17),(1,0)]:g.add_color_stop_rgba(s,*rgb(col),op*a)
 box(c,g,x-r,y-r,2*r,2*r)
def panes(c,x,y,size):
 # Draw before the nearer eaves; the rooftops occlude all distant windows.
 with at(c,x,y,size):
  for j in range(-3,3):
   dx=j*77+36
   headlight(c,dx,-93,86,.79)
   for n in range(5):
    box(c,'ffe693',dx+n*9-21,-132,5.1,78)
    box(c,'fffad5',dx+n*9-20,-123,3.2,29)
   for m in range(4):stroke(c,'bc6635',(dx-25,-120+17*m),(dx+20,-120+17*m),1.9,1)
  for k in range(-6,7):
   box(c,'ffc251',26*k+12,-276,11,34)
   headlight(c,26*k+14,-254,36,.63)

def lamplight(c,t,lit):
 q=S(t,218.84,220.36)
 with at(c):
  c.push_group();c.set_source_surface(lit);c.paint_with_alpha(q);c.pop_group_to_source()
  q=S(t,220.85,222.23)
  # A wave of darkness reaches the last bay at the foot of the ridge.
  rad=12+1397*(1-q)
  m=cairo.RadialGradient(1120,690,.01,1120,690,rad)
  m.add_color_stop_rgba(0,0,0,0,1-S(t,222.08,222.24))
  m.add_color_stop_rgba(.68,0,0,0,1-S(t,222.08,222.24))
  m.add_color_stop_rgba(1,0,0,0,0)
  c.mask(m)
def maple(c,x,y,z,angle,pitch,phase):
 # The vein brightens just before the leaf turns edge-on.
 with at(c,x,y,z,angle,max(.08,z*abs(pitch))):
  left=[(0,31),(-16,27),(-23,37),(-44,36),(-58,45),(-52,25),(-87,15),(-65,11),(-70,-3),(-89,-37),(-55,-24),(-41,-25),(-26,-12),(-27,-62),(-17,-60),(0,-118)]
  for sign in (-1,1):
   with at(c,0,0,sign,0,1):
    dark=blend('9e1711','fb4614',phase)
    light=blend('ed4022','ffb52d',phase)
    poly(c,grad(0,31,-28,-82,dark if sign==1 else light,light if sign==1 else dark),left)
    line(c,'ffa33f',1.3,left,.8)
    for q in range(4):
     yp=16-21*q
     stroke(c,'ffc065',(0,yp),((-58,-80,-25,-15)[q],(32,-29,-50,-68)[q]),1.9,.1,.77)
  line(c,'ffcd6d',2,[(0,76),(10,41,-6,-56,0,-112)])

def fall(c,t,loc,chart):
 if t<220.72:return
 fade=S(t,221.87,222.78)
 box(c,'061217',-2,-6,1610,919,fade*.99)
 # The life of one red leaf lasts longer than the skyline.
 if t>=222.66:
  open_=S(t,222.66,223.18)
  c.push_group()
  chart(c,t,True);c.pop_group_to_source()
  g=cairo.RadialGradient(*loc,0,*loc,1370)
  edge=1.27*open_
  g.add_color_stop_rgba(0,0,0,0,1)
  g.add_color_stop_rgba(max(.0001,edge-.26),0,0,0,1)
  g.add_color_stop_rgba(max(.0002,edge),0,0,0,0)
  c.mask(g)
 if t>=223.17:return
 p=lin(t,220.72,223.15);lift=S(t,220.72,221.87);sink=S(t,221.86,223.08)
 size=(.41+1.66*bell(t-222.39,.335))*S(t,220.72,220.98)*(1-.94*sink**3)
 x=L(1231,723,lift)-227*sin(lift*pi)
 x=L(x,loc[0],sink)+221*sin(sink*pi)
 y=L(132,342,lift)+145*sin(lift*pi)
 y=L(y,loc[1],sink)-105*sin(pi*sink)
 turn=-1.82+6.6*lift+4*sink
 pitch=.62+.38*cos(4.12*lift+3.1*sink)
 fire=bell(t-222.75,.36)
 headlight(c,x,y,95+181*fire,.47*fire,'f95b15')
 for j in range(47):
  a=j*2.399
  r=(53+295*abs(sin(8*j)))*(1-S(t,222.54,223.09))
  glow=bell(t-222.51-j*.005,.22)
  if glow<.01:continue
  xx=x+r*sin(a+t*.7);yy=y+.68*r*cos(a+t*.8)
  stroke(c,('f35017',Y,'ffdd8c')[j%3],(xx,yy),vec((xx,yy),(x,y),.13),1+j%6,0,.8*glow)
 if size>.001:maple(c,x,y,size,turn,pitch,fire)
 if t>222.95:glint(c,*loc,8+89*bell(t-223.01,.072),'ffd86c')
