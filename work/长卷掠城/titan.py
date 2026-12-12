"""A low bank, a monumental silhouette, a single line running from the water to the men."""
from ink import *
from mountains import *
from palace import eave,tower
from vessel import boat
NIGHT='12141a'
RED='a1221c'
COPPER='a35624'
def sunset(c,t,x=1130,y=427,r=445):
 sky(c,'380f1c','e64b20','ffad36')
 for i in range(41):
  a=i*.1532+t*.028;u=2+.062*sin(i*988)
  poly(c,'ffce5b',[(x,y),(x+2150*cos(a),y+2150*sin(a)),(x+2150*cos(a+.044*u),y+2150*sin(a+.044*u))],.055+.04*cos(i*43))
 sun(c,x,y,r,False,t*.16)
 clouds(c,t,-237+t*6,242,1.55,'fff2a3',.24,14)
 for i in range(17):
  xx=x-r-56+i*29;yy=y-253+sin(i*75)*118
  stroke(c,'fff0ad',(xx,yy),(xx+366,yy),2.4,0,.58)
def dragon(c,t):
 # A carved head shaped by the negative space between the whiskers.
 with at(c,982,250,1.14,-.075):
  outline=[(-85,27),(-131,12,-154,-68,-202,-80),(-152,-69),(-216,-148),(-97,-84),(-136,-161),(-63,-109),(-25,-77),(42,-65),(95,-35),(166,-36),(191,-60),(200,-20),(183,3),(108,4),(73,21),(122,37),(177,34),(140,70),(77,72),(29,55),(7,138),(-54,173)]
  poly(c,NIGHT,outline)
  line(c,Y,4.7,outline)
  poly(c,COPPER,[(-116,-42),(-43,-54),(-83,-97),(7,-60),(108,-25),(152,-23),(185,-34),(188,-18),(173,-6),(74,0),(39,20),(87,46),(151,45),(135,58),(53,57),(-5,25),(-57,103),(-41,18)])
  poly(c,'e8a33c',[(-96,-49),(38,-53),(97,-25),(182,-34),(159,-22),(66,-12),(30,8),(11,6),(29,-23),(-20,-34)])
  poly(c,NIGHT,[(-26,-46),(37,-46),(73,-32),(37,-16),(4,-25)])
  oval(c,Y,34,-31,12,9);oval(c,K,36,-33,5,8)
  stroke(c,W,(22,-43),(66,-34),3)
  stroke(c,NIGHT,(154,-21),(136,-13),9)
  for j in range(5):
   x=104+14*j
   poly(c,'ffc758',[(x,0),(x+10,0),(x+4,7+(j%3)*4)])
  for j in range(6):
   x=-91+j*12
   poly(c,'6d2819',[(x+24,11),(x,-25),(x-18,-18),(x+4,-4),(x+1,43)])
   stroke(c,Y,(x,-27),(x+28,3),2.1)
  line(c,Y,4,[(96,3),(195,-7,196,94,278,72),(313,63,293,39,276,49)])
  line(c,COPPER,2.7,[(121,4),(178,4,222,125,298,89)])
  line(c,Y,3,[(-69,-74),(-161,-142,-201,-118,-223,-205)])
  for j in range(7):
   x=35+j*12
   stroke(c,'6e311c',(x,60),(x-47,168-j*11),6)
def leviathan(c,t):
 # Reverse perspective of successive projecting roofs, gallery rail, gold leaf hull.
 with at(c,340,480):
  for k in range(3):
   x=-29*k;y=-62*k;w=356-k*75
   box(c,NIGHT,x-w*.8,y-98,w*1.6,112)
   for j in range(-8,9):
    u=x+j*w*.092
    box(c,RED,u,y-75,8,70)
    box(c,Y,u,y-55,2,50)
    if (j%2)==0:box(c,'d77822',u+11,y-48,7,26)
   with at(c,x,y):
    eave(c,w,-85,82)
  for i in range(9):
   x=-294+i*87
   y=-278-33*cos(9*i)+i*9
   stroke(c,NIGHT,(x,16),(x,y-43),7,.44)
   streamer(c,x,y-35,207+35*(i%3),35+i*2,t,RED if i%2 else 'c12619',2*i,-34)
   oval(c,Y,x,y-39,4)
 # From stern to sharply swept bow. The curves continue above the last pavilion.
 hull=[(-215,442),(291,544,770,531,873,405),(918,345,908,287,855,182),(1005,220),(1043,375,1018,576,754,648),(609,696,-83,698,-258,674)]
 poly(c,NIGHT,hull)
 line(c,Y,6,hull[:3])
 for j in range(7):
  y=463+j*31
  line(c,[Y,'702217',COPPER,'48251c'][j%4],5 if j%3 else 8,[(-198,y),(365,y+76-9*j,879,583+j*24,931+9*j,320+j*12)])
 for j in range(63):
  x=j*14;y=544-.00027*(x-370)**2-.00000058*max(0,x-525)**3
  stroke(c,'74331d',(x,y),(x+28,y+91-18*cos(j)),4)
  if j%3==2:oval(c,Y,x+11,y+18,2.8)
 for j in range(34):
  x=26*j;y=510-.00021*(x-380)**2-.00000087*max(0,x-502)**3
  box(c,NIGHT,x,y-33,28,42);box(c,RED,x+1,y-29,22,25);box(c,Y,x+1,y-28,21,2)
  stroke(c,Y,(x,y-40),(x,y),2.6,1)
  if j%4==0:
   stroke(c,K,(x,y-7),(x,y-135),4)
   streamer(c,x,y-130,135,21,t,R,j,-17)
  oval(c,Y,x,y-40,3)
 for i in range(11):
  yy=249+i*23
  x=948+42*sin(.36*i)
  poly(c,'9e4c21',[(x-29,yy),(x+18,yy+4),(x+2,yy+25)])
  stroke(c,Y,(x+7,yy+20),(x-43,yy),4)
 dragon(c,t)
def tiny(c,x,y,sz,t,h):
 # Distinct foot plants and shoulder angles at each depth. The front line catches the light.
 with at(c,x,y,sz):
  v=sin(t)
  for s in (-1,1):
   a=s*v;d=3.8*max(0,s*cos(t))
   line(c,h,2.45,[(0,-10),(4+a*3,-6-d*.72),(a*6,-1-d),(a*6+3,-1-d)])
  poly(c,h,[(-6,-6),(-1,-14),(6,-20+v),(10,-20+v),(8,-16),(4,-11),(5,-7)])
  poly(c,h,[(-1,-12),(-10,-8),(-2,-9),(1,-10)])
  stroke(c,'9a4324',(-1,-13),(4,-10),.62)
  oval(c,h,7.9,-22.4+v,1.13)
  poly(c,h,[(11,-21+v),(13,-19+v),(11,-19+v)])
  stroke(c,Y,(6,-19+v),(-2,-11),.65)
  oval(c,h,10,-20+v,2.45)
  line(c,h,1.65,[(7,-17+v),(11,-14+v),(13,-18+v)])
  stroke(c,R,(9,-21+v),(1,-20+v),.9)
  stroke(c,'b24321',(11,-21+v),(7,-21+v),.6)
def burden(c,n):
 t=n/30;d=(n-363)/24
 p=1-(1-sat(d))**4
 sunset(c,t,1148,414,387+47*p)
 peaks(c,705,23*t,444,('853626','e88b3a','ef9238'),29)
 peaks(c,665,24*t,229,('5b2925','b55529','f79035'),11,True)
 for j in range(3):tower(c,1250+146*j,608,.41-.11*j)
 poly(c,'652b20',[(1081,623),(1228,594),(1320,603),(1402,577),(1710,601),(1670,650)])
 water(c,t,1191,608,945,True)
 for i in range(4):
  with at(c,993+i*213+29*d,638+9*i,.147+i*.047):
   boat(c,t)
 birds(c,t,1444+72*d,180-39*d,.83,16)
 # Flags and near and far craft slide past each other on the slow settle.
 with at(c,-30+34*p,2+6*p,.92+.025*p):
  leviathan(c,t)
  for j in range(10,34,2):
   xx=26*j;yy=510-.00021*(xx-380)**2-.00000087*max(0,xx-502)**3
   oval(c,NIGHT,xx+11,yy-56,5.6)
   poly(c,NIGHT,[(xx-1,yy-31),(xx+4,yy-50),(xx+16,yy-50),(xx+23,yy-31)])
   oval(c,NIGHT,xx+11,yy-62,3)
   stroke(c,Y,(xx+8,yy-57),(xx+15,yy-55),1.5)
  for j in range(130):
   xx=j*6.4;yy=680-63*(xx/810)**4
   stroke(c,'fbc667',(xx,yy),(xx-74*sin(j),yy),2.5,0,.47)
 clouds(c,t,-330*d,605,.63,'ffe68d',.17,15)
 for j in range(3):
  baseline=[693,776,905][j]
  col=['49211d','271c1b','0b171c'][j]
  scale=[1.24,2.88,4.95][j]
  spacing=24.4*scale
  dx=spacing*(.69*d+.57*j)
  points=[(730+35*p,534+j*9),(984+dx,baseline-19*scale),(1610,baseline-19*scale)]
  line(c,'180f13',2.4+1.3*j,points)
  line(c,Y,.77,points,.72)
  box(c,col,0,baseline,1600,12)
  if j<2:
   h=[72,126][j]
   box(c,grad(0,baseline+11,0,baseline+h+2,'f6ad48','ad4921','db7935'),0,baseline+12,1600,h)
   for k in range(149):
    a=(k*92-150*d*(1+j))%1640
    b=baseline+17+(k*71)%(h-10)
    stroke(c,'ffe599',(a,b),(a-87,b),1.7,0,.57)
  line(c,'ffbb59',1.5,[(0,baseline),(1600,baseline)])
  for i in range(-3,100):
   x=dx+i*spacing
   if x>1660:break
   tiny(c,x,baseline,scale,6*t+2.41*i+j,col)
  line(c,NIGHT,.96*scale,[(-15,baseline-scale*19),(1650,baseline-scale*19)])
 flecks(c,t,185,0,7)
