from ink import *
from mountains import *
from palace import tower
# Camera height, pitch, roll and track in distance units. The canal is 196 units wide.
def dive(c,n,big=False):
 t=n/30;u=(n-186)/28
 v=S(u);p=.46*v+.54*u
 f=994;pitch=1.176-1.081*p
 height=52+967*(1-p)**1.92
 if big:
  height+=2250*(1-p)**3.2
  pitch+=.264*(1-p)**1.5
 travel=643*(p-.08*sin(pi*p))
 drift=(35 if big else 91)*(1-v)-18
 roll=-.65*(1-p)**1.3+.066*sin(pi*p)
 a,b=sin(pitch),cos(pitch)
 def P(x,z,h=0):
  y=height-h;d=z-travel
  zcam=max(5.,b*d+a*y)
  return 800+(x-drift)*f/zcam,444+f*(y*b-d*a)/zcam
 top=444-f*a/b
 sky(c,'273f4a','fac66b','ecd894')
 sun(c,876,top-34,186,True,t*.06)
 if top>-60:
  horizon(c,t,100*p,top+120,0)
 with at(c,800,444,1,roll):
  c.translate(-800,-444)
  # Clip the relief at the near plane. Far parallax comes from its very different camera-space depth.
  zmin=travel+max(-3210 if big else -278,(-a*height+22)/b)
  zmax=6500
  zgrid=[zmin+(zmax-zmin)*(j/43)**2 for j in range(44)]
  def shore(x):return [P(x,z) for z in zgrid]
  h=top+max(7,170*p)
  waterline=P(0,zmax)[1]
  box(c,grad(0,waterline,0,1120,'fff4ba','ffbd46','e97b2d'),-630,waterline,2930,3500)
  for k in (-1,1):
   edges=shore(k*98)
   poly(c,'244a48',edges+[(800+k*2700,waterline),(800+k*2700,2350),(edges[0][0],2410)])
   for i in range(38 if big and height>1130 else 18):
    lateral=109+i*78
    z0=3+i*46
    for j in range(59 if big and height>900 else 32):
     z=3210-129*j+z0
     if z+131<zmin:break
     near=max(z,zmin);far=z+131
     color=['152e3a','284947','537260','345951','658063','214044','395e54','285048'][(i*53+j*32+(i+5)*(j+9)+k)%8]
     x=k*lateral;xx=k*(lateral+77)
     tile=[P(x,near),P(xx,near),P(xx,far),P(x,far)]
     poly(c,color,tile)
     line(c,'baa963',.71,tile,.61)
     if (i+j)%3==1:
      for row in range(7):
       q=k*(lateral+row*10+6)
       line(c,'e9b86d',.93,[P(q,near),P(q,far)],.52)
   poly(c,'e6ab4d',edges+shore(k*108)[::-1]);line(c,W,1.8,edges)
   for j in range(125,0,-1):
    z=j*23
    if z<zmin+15:continue
    xx,yy=P(k*115,z)
    sz=yy-P(k*115,z,10)[1]
    if -170<xx<1760 and sz>2:
     tree=k*(118+(j%3)*6)
     poly(c,K,[P(tree-3,z),P(tree,z-12,11),P(tree+3,z)])
     if j%13==1:
      x=tree+k*27
      poly(c,'2b1f19',[P(x-8,z),P(x+8,z),P(x+8,z+42,7),P(x-8,z+42,7)])
      poly(c,'973721',[P(x-10,z,7),P(x,z-3,16),P(x,z+46,16),P(x-10,z+44,7)])
   for j in range(84):
    z=3073-j*36.39
    if z<zmin+36:break
    for b0 in range(3):
     centre=182+775*(.5+.5*cos(j*81+b0*17))
     for m in range(9):
      x=k*(centre+54*cos(m*9+j));zz=z+22*sin(m*57+b0)
      shade=['243d39','203938','294c45','355549'][m%4]
      hh=6+5*(m%4)
      poly(c,shade,[P(x-6,zz),P(x-2.7,zz,hh*.43),P(x-4.7,zz,hh*.35),P(x-1.7,zz,hh*.75),P(x-2.7,zz,hh*.69),P(x+.4,zz,hh),P(x+4,zz,hh*.5),P(x+2.6,zz,hh*.56),P(x+5,zz,hh*.3),P(x+2.4,zz,hh*.38),P(x+6,zz)])
      if j%3==1:
       line(c,Y,.7,[P(x-6,zz),P(x+.4,zz,hh)],.55)
  for j in range(290):
   z=(j*31.95-37*t)%2340
   if z<zmin:continue
   x=93*cos(j*13.7)
   line(c,W if j%6 else 'ba6e29',1.6,[P(x-1,z),P(x+6*cos(j),z+13)],.68)
  # Descend between two rows of barges. Draw the roofs in world space.
  for j in range(26 if big else 13,-1,-1):
   x=34 if j%2==1 else -35
   z=655+j*157-(t-6.2)*29
   if z<zmin+44:continue
   def hull(arr,col):poly(c,col,[P(x+dx,z+dz,w) for dx,dz,w in arr])
   Lz=52 if j%5 else 68
   for k in (-1,1):
    for r in (0,6,11):
     line(c,W,2,[P(x+k*9,z-Lz),P(x+k*(19+.44*r),z+21+r),P(x+k*(27+.4*r),z+Lz+80+r)],.81-r*.025)
   hull([(-12,Lz,0),(-13,-Lz+17,0),(0,-Lz,0),(13,-Lz+17,0),(12,Lz,0)],K)
   hull([(-12,-34,0),(12,-34,0),(12,-34,13),(0,-34,20),(-12,-34,13)],'7d2419')
   for l in (-9,-6,-3,0,3,6,9):
    hull([(l-1,-35,3),(l+1,-35,3),(l+1,-35,11),(l-1,-35,11)],'ef9738')
   for k in (-1,1):
    hull([(k*10,35,12),(k*10,-33,12),(k*10,-33,1),(k*10,35,1)],'942416')
    for m in range(9):
     zz=-31+7*m
     hull([(k*10,zz,9),(k*10,zz+3,9),(k*10,zz+3,4),(k*10,zz,4)],'f5af57')
    hull([(0,-36,20),(0,38,20),(k*14,38,13),(k*14,-36,13)],'602326' if k<0 else R)
    line(c,Y,1.7,[P(x,z-36,20),P(x+k*14,z-36,13),P(x+k*14,z+38,13)])
    line(c,Y,1.1,[P(x+k*10,z-33,2),P(x+k*10,z+38,2)])
    for m in range(6):line(c,Y,1,[P(x,z-32+13*m,20),P(x+k*14,z-32+13*m,13)],.71)
   hull([(-2,-36,10),(2,-36,10),(2,-36,38),(-2,-36,38)],K)
   hull([(0,-36,38),(-8,-26,38),(-18,-1,33),(-9,-29,29),(0,-36,28)],A)
  if waterline>-50:
   haze=cairo.LinearGradient(0,waterline-117,0,waterline+350)
   haze.add_color_stop_rgba(0,1,.81,.43,0);haze.add_color_stop_rgba(.27,1,.83,.45,.5);haze.add_color_stop_rgba(.61,1,.89,.49,.19);haze.add_color_stop_rgba(1,1,.85,.51,0)
   box(c,haze,-340,waterline-120,2400,490)
  # Foreground cloud passes in front of the camera and breaks into wisps.
  if u<.81 and not big:
   for k in (-1,1):
    clouds(c,t,-174+k*1357*p,345+k*(395+758*p),2.84+.87*p,'cad6b0',.86*(1-S(u,.15,.74)),73+k)
    clouds(c,t,-420+k*733*p,411+k*(220+526*p),1.46+.91*p,'f6e3ab',.65*(1-S(u,.21,.75)),43+k)
def low(c,n):
 t=n/30;u=(n-214)/18
 sky(c,'547879','ffc876','e78f46')
 sun(c,871-u*150,254,212,True,t*.05)
 clouds(c,t,-u*712,209,.89,'efd393',.71)
 horizon(c,t,493*u,590,0)
 tower(c,1284-u*565,539,.87)
 with at(c,1284-u*565,525):
  poly(c,'163639',[(-360,43),(-135,18),(-52,-5),(57,2),(122,26),(291,41)])
  for i in range(24):pine(c,-184+i*16,16+abs(i-12)*1.7,.43+.22*sin(i*21),K)
 water(c,t,845,564,967)
 for j in range(6):
  skiff(c,t,440*j-426*u+60,584+j%3*33,200-j%3*33,True)
 royal(c,t,518+604*u,683+75*u,852+354*u,True)
 # Splash crowned with foam at the prow.
 for j in range(106):
  dt=(t*1.76+j*.84)%1
  x=518+604*u+.356*(852+354*u)+dt*(65*cos(j*28)-243)
  y=686+75*u-dt*(1-dt)*(126+106*cos(j*9))
  oval(c,W,x,y,1+2.6*abs(sin(j)),1.4,.8*(1-dt))
 for j in range(4):stroke(c,W,(232+508*j-206*u,781+j%3*54),(550+j*560-1600*u,741+j%3*64),4,.25,.6)
 birds(c,t,522-480*u,153,1.05,8)
 rushes(c,t,-u*1520,974,2.73)
def canal(c,n):
 if n<214:dive(c,n)
 else:low(c,n)
