"""One wavefront, from the sunbird's stone through the opening of the river gorge."""
from ink import *

FOAM='ffedaf'
OX='193e48'
X0,Y0,HORIZON=836,619,119

def wavefront(c,t,hit):
 age=t-hit
 if age<=0 or age>1.04:return
 # Reflected light and the smaller concentric rings left inside the impact.
 if age<.41:
  for j in range(7):
   r=1820*max(0,age-.027*j)
   if r<=0:continue
   def ring(i):
    a=TAU*i/84
    scale=1/(1-r/1015*sin(a))
    return X0+r*cos(a)*scale,HORIZON+(Y0-HORIZON)*scale
   ps=[ring(i) for i in range(85)]
   line(c,OX,11,ps,.82)
   line(c,FOAM if j%2==0 else '9be5cb',5.2,ps,.91)
 # Impact crown, then the near arc breaks and carries the eye over its lip.
 if age<.47:
  p=age/.47
  for k in (-1,1):
   for j in range(5):
    h=(439-31*j)*4*p*(1-p)
    w=p*(518+72*j)
    with at(c,X0,Y0,k,0,1):
     profile=[(0,0),(w*.48,-.32*h,w*.72,-h,w,-h),(w*.81,-.54*h,w*.61,-.18*h,w*1.02,-.09*h),(w*.66,32*p),(0,3)]
     poly(c,('153d4b','457d79','467f77','8cc0a4','244e57')[j],profile)
     line(c,FOAM,4,profile[:3])
 # Invert x(theta)=r*cos(theta)/(1-q*sin(theta)) for the near half of a circle.
 # The camera backs up with the breaker once it spans the frame.
 r=1820*age+2310*max(0,age-.14)**2
 q=r/1015 if r<540 else .69-(.69-540/1015)*exp((540-r)/161)
 radius=r/sqrt(1-q*q)
 x0=max(-119,X0-radius);x1=min(1720,X0+radius)
 if age>.082:
  def taper(x):
   return 1-S(abs(x-X0)/radius,.65,.997)*(1-S(radius,819,981))
  def front(x):
   rel=(x-X0)/r
   sn=(q*rel**2+sqrt(max(0,1-(1-q*q)*rel**2)))/(1+q*q*rel**2)
   depth=1/(1-q*sn)
   edge=min(1,abs((x-X0)/872))**1.48
   phase=x*.013-14*age
   spill=S(age,.336+.152*edge,.648+.26*edge)
   h=S(age,.137,.347)*(650+23*sin(phase)+14*sin(phase*2.37)+7*sin(phase*6.4))*(1-spill)*taper(x)
   return HORIZON+(Y0-HORIZON-h)*depth
  count=max(31,round((x1-x0)/10))
  lip=[(L(x0,x1,i/count),front(L(x0,x1,i/count))) for i in range(count+1)]
  base=[(x,y+taper(x)*(61*S(age,.082,.139)+1630*S(age,.149,.331))) for x,y in lip]
  # Fine grain follows streamlines on the face, including the frames of full occlusion.
  top=min(350,min(y for x,y in lip))
  poly(c,grad(0,top,0,1190,'79bfa0','23696d','0c3844','0a2235'),lip+base[::-1])
  c.save();path(c,lip+base[::-1]);c.close_path();c.clip()
  for j in range(21):
   phase=age*10+j*.53
   strip=[(x,y*.46+57*j+54*sin(x*.005+phase)+175*age) for x,y in lip]
   line(c,'a4dfc4' if j%2 else '153644',4 if j%3 else 16,strip,.20)
  for j,col in enumerate(('7defcc','76cbab','82cdb2','55b4a2')):
   line(c,col,38-j*6,[(x,y+31+j*28+13*sin(x*.016+j)) for x,y in lip],.54)
  for i in range(158):
   b=(i*.7531)%1
   k=-1 if b<.5 else 1
   x=L(x0,x1,b);h=front(x)
   v=(age*2.3+.77*i)%1
   y=h+v*1062
   tilt=k*(82+97*cos(x*.012+age*8))
   stroke(c,'bce1ba' if i%3 else FOAM,(x,y),(x+tilt,y+124+96*cos(i*34)),1.8+4*abs(cos(9*i)),.12,.56)
  c.restore()
  line(c,OX,16,lip);line(c,FOAM,7.5,lip)
  for j in range(3):line(c,'9de6cb',3+j,[(x,y+15+j*13+5*sin(.015*x+j)) for x,y in lip],.88)
  for i in range(186):
   b=(i*.6143)%1
   x=L(x0,x1,b);h=front(x)
   p=(2.5*age+i*.328)%1
   k=-1 if b<.5 else 1
   y=h-210*p*(1-p)*abs(cos(33*i))*S(age,.082,.216)
   stroke(c,FOAM if i%4 else '8bdecb',(x,y),(x+k*(7+13*p),y+5+11*p),2+i%8,.33,.93)
 # Ballistic spindrift persists over both spaces. Its clock never restarts.
 for i in range(214):
  p=age*(.87+.19*sin(47*i))
  k=1 if i%2 else -1
  rate=k*(331+1532*abs(sin(41*i)))
  lift=1218+2181*abs(cos(13*i))
  def point(a):return X0+a*rate+137*a*a,Y0-lift*a+3384*a*a
  x,y=point(p)
  if -80<x<1690 and -110<y<972:
   stroke(c,FOAM if i%3 else '9ce4d0',(x,y),point(max(0,p-.018)),3+i%8,.12,.88)

def river(c,t,u,v,hut,halo):
 # Fixed banks in world space. The camera moves past the pilings, against the current.
 zcam=83*u+157*v
 eye=66-142*u+79*v
 horizon=336+39*v
 def P(lane,z,h=0):
  f=914/max(23,z-zcam)
  mid=62*sin(z*.008)+39*sin(z*.013+2)+23
  width=157+18*sin(z*.0088+.32)
  return 800+(mid+lane*width-eye)*f,horizon+(123-h)*f
 lo=zcam+136
 grid=[lo+((j/65)**1.9)*(1880-lo) for j in range(66)]
 far=P(0,1880)[1]
 box(c,grad(0,far,0,907,'aac4a0','3b7b78','194855','071e2c'),-40,far,1700,810)
 # Waterlogged tree line on the upper bank. Leave a gap where the river winds inland.
 for i in range(56):
  x=34*i-89-zcam*.54
  if abs(x-P(0,1880)[0])<94:continue
  y=far-2+9*sin(i*71)
  h=53+39*sin(3.67*i)
  stroke(c,'122d32',(x,far+43),(x+h*.17,y-h),7,.64)
  for j in range(3):
   xx=x+h*.11+13*j;yy=y-(.97-j*.21)*h
   poly(c,'1e4543' if i%2 else '27504c',[(x-32,yy+24),(xx,yy-5),(xx+59,yy+17),(xx+97,yy+32),(x+29,yy+21)])
   stroke(c,'8e9e6a',(xx,yy-3),(xx+78,yy+26),1.2)
 for k in (-1,1):
  foot=[P(k,z) for z in grid]
  rim=[P(k*1.054,z,15+2*sin(z*.067)) for z in grid]
  back=800+k*3540
  poly(c,grad(0,far-42,0,929,'44675c','223e3b','101f26'),rim+[(back,rim[-1][1]),(back,1222)])
  poly(c,'48382a',rim+foot[::-1])
  line(c,'d69e5c',3,rim)
  for j in range(1,65):
   z=grid[j];f=914/(z-zcam)
   if j%2==1:
    line(c,'73533a',1.7*f,[rim[j],foot[j]])
    line(c,'dfbd77',.9*f,[P(1.08*k,z,16),P(1.29*k,z,16)],.57)
  for m in range(3):
   line(c,FOAM if m==0 else 'a8d6b4',3-m*.8,[P((.986-.019*m)*k,z,1+sin(z*.11+6*t)) for z in grid])
  # Puddles and rushes lie beyond the raised floodbank, never across the channel.
  for i in range(106):
   z=434+((i*171.7)%1335)
   lane=k*(1.27+(i*1.87)%3.76)
   x,y=P(lane,z,10)
   if not -115<x<1725:continue
   f=914/(z-zcam)
   stroke(c,'80b3a4',(x-27*f,y),(x+41*f,y-2),1.66*f,.24,.45)
   if i%3:continue
   for n in range(5):
    h=(7+7*abs(sin(i+n*23)))*f
    end=x+h*(.13+n*.137+.18*sin(6*t+i))
    stroke(c,'101f24',(x+n*f,y),(end,y-h),2.8*f,.15)
    stroke(c,'c7ab60',(end,y-h),(end+1.6*f,y-h-3*f),1.9*f,1)
  for j in range(28,0,-1):
   z=75*j+15*k
   if z<lo:continue
   x,y=P(1.09*k,z,14);f=914/(z-zcam)
   if not -60<x<1665:continue
   high=21+7*sin(31*j)
   tip=P(1.11*k,z,high+15)
   stroke(c,'162421',(x,y),tip,f*5.4,.84)
   stroke(c,'b48249',(x-1.5*f,y),(tip[0]-f,tip[1]),1.04*f,.83)
   if j<28:line(c,'85532d',1.8*f,[P(1.09*k,z,26),P(1.093*k,z+41,24),P(1.09*k,z+75,26)])
 # Convected flow marks and broad bands of lighter sediment.
 for i in range(29):
  s=(i-14)/15
  pts=[P(s+.03*sin(.035*z+5*t+i),z,3*cos(.024*z+6*t+i)) for z in grid]
  line(c,'d2cb8d' if i%3 else '68cbb4',2+(i%7)**2*.33,pts,.27)
 for i in range(365):
  z=(i*183.76-272*t)%1880
  if z<lo+2:continue
  s=.94*sin(i*321)
  length=13+32*(.5+.5*sin(77*i))
  ratio=914/(z-zcam)
  line(c,W if i%5 else '0c3541',max(1,ratio*.72),[P(s,z),P(s+.007,z+length*.6),P(s-.009,z+length)],.71)
 for j in range(7,-1,-1):
  z=334+126*j
  if z<lo:continue
  x,y=P(1.43+.19*sin(j*29),z,16);f=914/(z-zcam)
  if not -210<x<1870:continue
  with at(c,x,y,(.276+.032*cos(j*7))*f):
   poly(c,'1b2c28',[(-151,4),(164,-2),(224,18),(-222,23)])
   hut(c,0,3,1,True)
   stroke(c,K,(-114,-132),(118,-132),10,1)
   halo(c,8,-67,115,'ff9a35',.36)
 # Ground the witness on the wet edge of a foreground levee.
 edge=[(-14,731),(126,737),(334,742),(635,756),(951,738),(1344,769),(1661,759)]
 poly(c,grad(0,733,0,972,'314b40','101e22','08151d'),edge+[(1661,950),(-21,943)])
 line(c,'d2aa64',3,edge)
 for i in range(117):
  x=(i*93.17-zcam*3)%1820-181
  y=779+131*abs(cos(63*i))
  stroke(c,'9e935e' if i%2 else '548275',(x,y),(x+19+52*abs(sin(i)),y-7),3.1,.15,.68)
