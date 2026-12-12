"""One continuous contour runs from the shoulder, along the jaw, to the brow.
Profile points are rotated around the ear. Neck endpoints stay rooted in the collar."""
from ink import *
def porter(c,shoulder,q,load,lead,m=0):
 x,y=shoulder
 tilt=.01+.33*load+.067*sin(2*q*TAU) - .184*m
 # Ear, jaw and nape share the shoulder's coordinate system throughout the step.
 with at(c,x,y):
  u=15.3+3*load;v=-25.7+3.55*load-1.7*m
  z=.163 if lead else .148
  co=z*cos(tilt);si=z*sin(tilt)
  def pt(a,b):return u+a*co-b*si,v+b*co+a*si
  form=[(-18,-10),(-10,-15),(-5,-16),pt(-46,-32),pt(-32,-103),pt(41,-113),pt(88,-79),pt(105,-48),pt(100,-27),pt(129,2),pt(128,6),pt(112,11),pt(113,19),pt(108,24),pt(109,30),pt(104,34),pt(103,45),pt(96,55),pt(73,55),pt(48,49),(23,-8),(21,2),(4,5)]
  poly(c,'a35129',form)
  line(c,'161b1a',.85,form[:-3])
  poly(c,'653121',[(-7,-14),pt(-30,-18),pt(9,1),pt(53,47),(20,-8),(7,-6)])
  poly(c,'df883e',[(-4,-12),pt(-13,15),pt(22,40),(11,-10),(0,-6)])
  stroke(c,'ffd273',(0,-13),pt(-19,12),1.75)
  stroke(c,'df8636',(12,-4),pt(42,39),2.3)
  stroke(c,'62291c',(9,-3),pt(24,26),.93)
  with at(c,u,v,z,tilt):
   s='f4b55c' if lead else 'd68841';w='ffe396' if lead else 'dda250';b='65311e';h='101c1e'
   # Hairline, topknot and the cloth that streams from it.
   streamer(c,-65,-77,307 if lead else 180,26,q,'b92d19' if lead else '374746',.9,55)
   if lead:streamer(c,-72,-71,394,14,q,'ed5129',3,61)
   poly(c,h,[(-58,24),(-73,13),(-92,-51,-81,-92,-36,-110),(-10,-132,71,-126,96,-71),(79,-55),(50,-44),(38,-16),(12,-6),(-10,16),(-38,25),(-53,42)])
   oval(c,h,-51,-114,38,24);oval(c,h,-74,-113,18,20)
   stroke(c,'b66931',(-41,-113),(-68,-135),5.5)
   for i in range(8):
    line(c,'a36633',1.15,[(-74,-72+6*i),(-50,-58+5*i,-15,-53+2*i,24,-77+5*i)],.58)
   for i in range(5):
    line(c,'b87f3c',1.25,[(-39+i*6,-108),(-26+i*5,-121,36+i*5,-118,66+i*6,-84)],.85)
   poly(c,s,[(27,-45),(85,-65),(102,-46),(98,-27),(126,2),(111,6),(95,1),(80,9),(106,10),(108,20),(93,16),(75,23),(67,39),(42,24),(21,1)])
   poly(c,w,[(82,-55),(99,-46),(95,-30),(74,-34),(55,-48)])
   poly(c,w,[(97,-27),(125,2),(113,2),(97,-11)])
   poly(c,'be6532',[(31,-5),(70,-15),(87,-8),(46,11),(36,0)])
   poly(c,w,[(52,-7),(84,-16),(81,-9),(94,-6),(59,0)])
   poly(c,b,[(45,-38),(92,-32),(82,-16),(39,-24)])
   # Eyebrow and narrowing eyelid
   poly(c,h,[(29,-51),(53,-50),(96,-36),(87,-29),(61,-39)])
   blink=1-S(load,.37,.86)
   poly(c,'f6be70',[(51,-24),(71,-24-5*blink),(84,-21),(72,-19),(58,-20)])
   oval(c,h,73,-22-1.3*blink,2.5,2.5+blink)
   stroke(c,h,(85,-22),(51,-22-5*blink),4)
   stroke(c,b,(66,-16),(37,-22),2)
   stroke(c,b,(61,-14),(43,-14),1.7)
   stroke(c,b,(97,-10),(101,2),5)
   poly(c,h,[(109,6),(101,2),(93,5),(99,8)])
   poly(c,b,[(86,6),(91,10),(74,16),(61,32),(65,18)])
   poly(c,h,[(111,14),(96,11),(77,19),(68,31),(91,21),(109,21)])
   poly(c,'f8d482',[(85,23),(101,20),(109,23),(107,26),(84,28)])
   poly(c,h,[(107,28),(90,29),(82,32),(104,33)])
   # Short beard is the shadow under the cheek and chin.
   poly(c,h,[(13,1),(42,29),(66,39),(87,39),(100,34),(103,46),(92,59),(54,55),(24,35)])
   stroke(c,'d77b38',(42,35),(79,48),5)
   for j in range(12):
    xj=21+6*j
    stroke(c,h,(xj,11+1.97*j),(xj+7,29+1.76*j),1.66)
   poly(c,s,[(7,-18),(-8,-29,-27,-21,-18,-4),(-17,6,4,18,10,-1)])
   line(c,b,3,[(-13,-10),(-18,-21,3,-24,2,-8),(-8,-10),(-4,1)])
   poly(c,R if lead else '374746',[(-87,-69),(-37,-84,33,-89,86,-82),(98,-61),(12,-63,-58,-45,-82,-43)])
   line(c,'ff8844' if lead else 'dda250',3,[(-80,-66),(-21,-82,48,-83,89,-77)])
   stroke(c,'77211d' if lead else K,(-78,-52),(44,-76),8)
   poly(c,'792317',[(-80,-77),(-105,-85),(-97,-60),(-112,-47),(-84,-45)])
   stroke(c,R,(-96,-77),(-92,-43),12)
   if lead:
    # A glint travels down the temple in step with the effort.
    for j in range(3):
     dt=(q*.53+.34*j)%1;xx=26+12*j-5*dt;yy=-26+48*dt
     stroke(c,w,(xx,yy),(xx+3,yy-11),2.3,0,sin(pi*dt))
     oval(c,w,xx,yy,1.18,2.3,sin(pi*dt))
  # The collar overlaps the neck and disappears into the torso.
  poly(c,'102125',[(-17,-10),(-4,-17),(17,-5),(24,4),(13,14)])
  stroke(c,'dea44c',(-10,-14),(19,-4),2.25)
  stroke(c,'3d6457',(-9,-11),(21,6),3.65)
