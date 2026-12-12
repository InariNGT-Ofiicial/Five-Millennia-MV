from ink import *
from writing import *
from atlas import waterway,geo,SUI,JIANGDU,base
from bronze import gate,roll
from refrain import glint
def map_scene(c,n):
 # The drop follows from her cheek to the Luo valley. The two maps have the same coordinates.
 x,y=geo(*SUI);endx,endy=geo(*JIANGDU)
 a=1-S(n,169,182);u=lin(n,168,176)
 b=S(n,207,215)
 mag=1+.028*sin(lin(n,178,216)*pi)+1.92*a+3.2*b*b
 targetx=L(x,734,a);targety=L(y,498,a)
 pivot=(endx,endy) if n>=207 else (x,y)
 screen=(L(endx,803,b),L(endy,452,b)) if n>=207 else (targetx,targety)
 with at(c,*screen,mag):
  c.translate(-pivot[0],-pivot[1])
  waterway(c,n)
 # Reflected circle spreads out from the historical city marker.
 xx,yy=targetx,targety
 if n<177:
  box(c,'030f17',0,0,1600,900,.76*(1-S(n,170,178)))
  if n<176:
   with at(c,xx,yy-333*(1-u*u),.91-.77*u):
    poly(c,'67a190',[(0,-91),(-13,-48,-58,-13,-47,17),(-36,69,28,83,45,16),(58,-17,9,-52,0,-91)])
    poly(c,grad(0,-85,0,59,'f4b555','fff0a5','ea982c'),[(0,-112),(-9,-55,-49,-7,-39,17),(-31,55,35,67,40,12),(45,-14,13,-48,0,-112)])
    glint(c,6,9,60)
 if 176<=n<193:
  for j in range(5):
   g=lin(n,175.75+j*.97,194)
   if g<=0:continue
   with at(c,xx,yy,1,0,.78):
    c.arc(0,0,12+1290*g**1.4,0,TAU);tint(c,Y,.87*(1-g)**2);c.set_line_width(2.5);c.stroke()
  glint(c,xx,yy,18+157*bell(n-177,1.81))
 op=S(n,174,181)*(1-S(n,204,211))
 if op>0:
  inscription(c,'隋','大业元年','',165,368,op)
  letters(c,'605年',160,632,37,'ffe2ac',1,space=.66,edge=3,op=op)
 if n>203:glint(c,L(endx,803,b),L(endy,452,b),33+119*bell(n-211,2.58))
def caption_jin(c,n):
 if n<65:gate(c,n)
 if 50<n<130:
  q=S(n,51,59)*(1-S(n,117,130))
  inscription(c,'永嘉','南渡','',1353,164,q)
