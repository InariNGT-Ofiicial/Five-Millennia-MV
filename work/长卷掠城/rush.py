"""A low tracking shot in the flower beds. No figure is assigned a name."""
from rider import *
from capital_city import goldleaf,bud

def pose(t):
 # The horse draws level on 满城, drops on 尽带 and overtakes on 黄金.
 beat=TAU*(1.91*(t-171.24)+.143*(t-171.24)**2/2)
 travel=S(t,169.98,171.6)
 across=S(t,171.41,173.29)
 leave=S(t,173.18,174.98)
 pace=S(t,171.78,172.49)*(1-S(t,173.06,174.2))
 gaze=.03+.97*S(t,171.67,172.47)
 x=-1372+1694*(1-(1-lin(t,169.98,171.73))**1.64)+175*across-76*pace+2010*leave**1.36
 zoom=.67+.32*travel+.21*pace+.078*across-.32*leave
 y=440+392*zoom+84*pace+34*leave+19*sin(beat)+8*sin(beat*2+.59)
 return (x,y,zoom,beat,pace,gaze)

def outrider(c,t,isolated=False):
 x,y,z,beat,pace,gaze=pose(t)
 if x>2400 or x<-1080:return
 angle=.213+.087*sin(beat-.54)+.335*pace-.052*S(t,173.27,174.35)
 shoulder=advect((0,0),-77,-298,angle)
 hand=(277+57*pace+22*sin(beat-.68),-163+30*sin(beat-.4)+9*cos(2*beat))
 with at(c,x,y,z,-.035+.032*sin(beat+.14)-.043*pace):
  at_bit=gallop(c,t,beat,pace)
  # A heavy cloak lags the torso, two smaller ends fly from the neck.
  # Thigh, saddle and split overskirt cover the lower edge of the cuirass.
  poly(c,INK,[(-225,336),(-169,-27),(109,-46),(385,139),(240,350)])
  poly(c,'98281d',[(-215,315),(-161,13),(65,2),(302,144),(151,332)])
  line(c,G,11,[(-154,11),(42,18),(271,156)])
  knot=advect((0,0),-39,-389,angle)
  colors=(INK,'9a1e1a','da331e','ffd158','67191a')
  silk(c,knot[0]-4,knot[1]+92,1060,312,beat*.57,.73,colors)
  silk(c,*knot,907,119,beat*.62,2.22,(INK,'c93321','ed5626',SUN,'7c1f1c'))
  cuirass(c,t,beat,angle,gaze)
  with at(c,17,63,1,.33+.06*sin(beat)):
   for w0,col in [(82,INK),(73,BR),(60,LAC)]:line(c,col,w0*2,[(-4,-25),(244,47),(192,195)])
   for i in range(4):
    with at(c,71-8*i,106-42*i,1,.036):scales(c,0,0,7)
  bridle(c,hand,at_bit,beat)
  arm(c,shoulder,hand,beat)
 if isolated:return
 # Falling nearer the road, pass isolated blooms at different depths.
 pulse=S(t,170.09,170.72)*(1-S(t,174.58,175.11))
 for j in range(24):
  v=(t-170.02-j*.193)/(.81+.22*cos(7*j))
  if not 0<v<1:continue
  xx=1870-2291*v
  yy=814+79*sin(8*j)+125*(v-.34)+63*cos(7*j+v*4)
  r=(54+135*cos(17*j)**2)*sin(pi*v)**.68*pulse
  bud(c,xx,yy,r,j)
 for j in range(79):
  v=(t-170.01-j*.056)/(.68+.19*cos(9*j))
  if not 0<v<1:continue
  xx=1706-2070*v
  yy=861-254*v+149*sin(j*2.41)+61*sin(j+v*4)
  a=sin(pi*v)*pulse
  goldleaf(c,xx,yy,a*(.32+1.01*sin(j)**2),3.5*v+j*.9,9*v+j,j)
