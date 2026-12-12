"""Embroidery, ceramic and metal details attached in the existing local frames."""
from ink import *
from refrain import glint
def ring(c,x,y,r,w=1,col=Y,alpha=1):
 c.arc(x,y,r,0,TAU);c.set_line_width(w);tint(c,col,alpha);c.stroke()
def boss(c,x,y,z,phase=0,jewel='jade'):
 palette={'jade':('a7f1bd','21867c','12373c'),'agate':('ffda8b','b42517','581e20'),'pearl':('fff6d4','eed596','9f7038'),'lapis':('b0d3df','294893','131a3e')}[jewel]
 with at(c,x,y,z):
  oval(c,'512417',0,0,11)
  ring(c,0,0,9,1.4,'ffcf75')
  for i in range(8):
   with at(c,0,0,1,i*TAU/8):
    oval(c,'e9a758',0,-11,1.55,2.8)
  oval(c,grad(-4,-5,4,6,*palette),0,0,6.7)
  ring(c,0,0,5.8,.77,palette[0],.6)
  oval(c,'fffce8',-2+cos(phase),-3,1.7,1.1)
def rosette(c,x,y,z,phase=0,co=Y,petals=8):
 with at(c,x,y,z,phase):
  for k in range(petals):
   with at(c,0,0,1,k*TAU/petals):
    line(c,co,1,[(0,-3),(-7,-9,-2,-10,0,-14),(2,-10,7,-9,0,-3)],.9)
    stroke(c,co,(0,-6),(0,-12),1.8)
  ring(c,0,0,3,.8,co);oval(c,co,0,0,1.5)
def tendril(c,x,y,z,col,angle=0):
 with at(c,x,y,z,angle):
  for d in (1,-1):
   with at(c,0,0,d,0,1):
    line(c,col,1.3,[(0,5),(9,-12,29,-9,25,1),(21,10,8,0,17,-1)],.85)
    for j in range(3):
     with at(c,4+6*j,1-2.3*j,1,-.6+j*.55):
      poly(c,col,[(0,0),(-6,-7,-1,-8,0,-13),(2,-9,3,-6,0,0)],.87)
def amber(c,t,u):
 # Flower, hairpin and pendant share the turn of the original coiffure.
 boss(c,65,-91,.86,5*t,'pearl')
 for j in range(7):
  with at(c,65,-91,1,TAU*j/7):
   line(c,'ffe3a2',1,[(0,-13),(-4,-20,1,-26,0,-31)],.91)
   oval(c,'ffe6a7',0,-35,1.7)
 for j in range(8):
  line(c,'ba7849',.65,[(9,-69+3*j),(32,-68+j,17,22,48,62-j*3)],.65)
 with at(c,-3,22,1,.16*sin(5*t+.1)+.32*u-.18):
  for i in range(3):ring(c,0,8+4*i,1.8,.9,W)
  with at(c,0,33,.48,0,1):ring(c,0,0,16,1.6,Y)
  line(c,'9be0bf',1.1,[(-3,22),(-8,38,1,46,1,41)])
  oval(c,W,-2,24,1.5,2.7)
  glint(c,-2,24,1+19*bell(t-47.51,.105),W)
def jade(c,r,q):
 # Two concentric rows of grain-shaped carvings.
 for i in range(53):
  with at(c,0,0,1,i*TAU/53):
   for j in range(2):
    x=r-95-j*22;y=6*j
    oval(c,'193637',x+1.9,y+1.6,6.3)
    oval(c,'71ae99',x,y,5.2)
    line(c,'c4e0b8',1.5,[(x,y),(x+2,y-8,x-11,y-8,x-7,y+1),(x-4,y+6)])
    oval(c,'ffeeac',x-2,y-2,1.7)
   stroke(c,'f5d276',(r-12,-7),(r-13,5),2,1,.72)
 for rr in (r-11,r-19,r-80,r-131,r-138):ring(c,0,0,rr,1.95,'f3d68c',.83)
 with at(c,0,0,1,-1.9+q*2.8):
  glint(c,r-16,-4,72,W)
def gauze(c):
 c.save();path(c,[(-6,-1),(-20,29,-19,51,-72,83),(-11,65,7,95,31,44),(62,12),(60,4),(14,15)]);c.clip()
 # A line of orchid leaves, in two thread colours.
 line(c,'ad9842',1.2,[(45,13),(8,53,-6,71,-52,73)])
 for j in range(6):
  with at(c,-36+11*j,62-2*j-.68*j*j,.83,.4-j*.13):
   stroke(c,M,(0,0),(4,-18),2.2)
   poly(c,M,[(-2,-8),(-9,-17,-6,-16,-5,-24),(1,-19,0,-13,-2,-8)],.85)
   oval(c,'b68b30',5,-18,2.5)
 c.restore()
def court(c,t,tilt):
 # Linked pearls and a pair of kingfisher inlays above the sleeve.
 with at(c,0,0,1,tilt):
  for j in range(11):
   with at(c,-42-j*8,-125-j*1.93,.32):
    oval(c,'fff2bf',0,0,6.5);oval(c,Y,0,3,3.5)
  boss(c,-41,15,.49,5*t)
  for j in range(2):
   with at(c,-41,17,1,(-1 if j else 1)*.21+.036*sin(t*5)):
    line(c,Y,.82,[(0,0),(-5,29),(-10,47)])
    for i in range(4):oval(c,'ffebbc',-5-i,30+3*i,1.55)
    oval(c,'307568',-10,48,2.7,5.2)
    oval(c,'fffaaa',-10.7,46,1.3)
  glint(c,-41,15,2+43*bell(t-142.71,.13),W)
 with at(c):
  path(c,[(-128,63),(-263,129),(-346,391),(-222,296),(-73,172),(-41,91)]);c.clip()
  for i in range(4):
   for j in range(5):
    x=-260+54*j+24*(i%2);y=84+i*45
    col='f0c278' if i%2==0 else 'badaab'
    rosette(c,x,y,1.02,i*.42,col)
    with at(c,x,y,1,-.07):line(c,col,1,[(0,-22),(-27,0),(0,22),(27,0),(0,-22)],.53)
  for j in range(4):
   boss(c,-137+18*j,101+13*j,.51,4*t)
def mail(c,t):
 # Gold knots on saddle cloth. The ties swing in the horse's local clock.
 for j in range(5):
  x=-52+j*16
  oval(c,'ffe7a5',x,-185,2.3)
  boss(c,x,-158,.29,3*t)
  with at(c,x,-144,1,.44+.21*sin(t*9+j*.73)):
   line(c,Y,1.6,[(0,0),(0,10)])
   oval(c,W,0,10,1.9)
   for d in range(3):stroke(c,('953021','df4a21','ff8c31')[d],(0,11),(-3+3*d+sin(11*t),24+3*sin(t+j+d)),2.6,.4)
 for x,y in [(157,-209),(112,-191),(189,-206)]:boss(c,x,y,.63,6*t,'agate')
 line(c,'f6cf7d',1.2,[(170,-220),(188,-215),(205,-209)])
 line(c,'5a3022',2.5,[(193,-237),(186,-239),(179,-236)])
 for j in range(6):stroke(c,'dfac5d',(139+j*7,-244-j*1.6),(113+j*8,-212-j*3),1.36)
 for j in range(5):
  line(c,'efa23e',1.8,[(205,-211+j*3),(206,-203+j*4,220,-200+j*3,224,-203+j*3)],.69)
def robe(c,t):
 # Couch the braided mantle along the two lower seams.
 for j in range(3):
  tendril(c,-10,-71+j*16,.49,'daa657',-.18)
 line(c,'e4b46f',1,[(-37,-84),(-6,-94),(27,-87)])
 boss(c,25,-161,.71,4*t,'agate')
 line(c,Y,1.3,[(-2,-147),(37,-151),(60,-147)])
 for j in range(6):stroke(c,'bf8853',(3+j*2,-150),(12+2*j,-165),.78)
 for j in range(3):stroke(c,'edbe65',(18,-89+j*2),(42+j*3,-58),2.1)
 oval(c,'f7ba64',122,-54,8,7)
 for j in range(4):stroke(c,'914720',(121+j*2,-59),(124+j*2,-52),1)
def trim(c,t):
 for j in range(11):stroke(c,Y,(-87+14*j,-45-1.25*j),(-78+14*j,-35-1.25*j),1.6)
 line(c,'e4ad60',1.3,[(-91,-37),(56,-52),(78,-48)])
 boss(c,-57,-20,1.02,4*t,'pearl')
 for j in range(5):
  oval(c,'e4ad64',-59,-4+j*8,2.4)
  stroke(c,'805029',(-55,3+j*8),(-30,0+j*8),1.4)
 with at(c,-47,-99,.49,-.3):rosette(c,0,0,1.93,.1,'eac273',6)
def fan(c,t):
 for i in range(48):
  with at(c,0,0,1,i*TAU/48):
   line(c,'87472d',1.7,[(-11,-150),(0,-143),(10,-150)],.77)
   oval(c,'fff5b3',0,-146,2.4)
 for i,(x,y,a) in enumerate([(-55,62,.41),(-26,54,1.27),(54,-39,-1.13),(85,-53,-1.21),(-1,-59,-.75)]):
  with at(c,x,y,1,a):
   poly(c,'395848',[(0,0),(-7,-18,-1,-23,5,-33),(12,-24,18,-11,0,0)])
   stroke(c,'e8b25b',(3,-4),(4,-29),1.5)
 for j in range(9):
  x=41+j*6;y=24+9*sin(j*.21+t*2)
  oval(c,'b2201a',x,y,2,4,.56)
 for j in (0,1):
  with at(c,70-20*j,58+13*j,1-.4*j,-.32):
   poly(c,'392121',[(-17,-11),(-2,-6),(11,-14),(19,-11),(1,4),(-20,-5)])
def steppe(c,t):
 for i in range(8):
  x=-179+i*40;y=-75+abs(x+17)*.205
  line(c,'ffcf75',1.6,[(x-22,y-22),(x,y-2),(x+20,y-22)])
  oval(c,'e6c493',x,y-11,3)
 boss(c,-89,-119,1.66,3*t,'lapis')
 for i in (0,1):tendril(c,-83+i*62,-171+i*6,1.05,'e6aa51',.19)
