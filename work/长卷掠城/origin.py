"""First chapter of the continuous film; t is absolute seconds."""
from origin_dawn import *

def draw(c,t):
 if t<3.10:title(c,t)
 elif t<4.91:
  from genesis import split
  split(c,t)
  if t<3.38:
   c.push_group();title(c,t);c.pop_group_to_source();c.paint_with_alpha(1-S(t,3.09,3.37))
 elif t<6.46:sculpt(c,t)
 elif t<9.37:sands(c,t)
 elif t<12.37:
  from solar import shooting,record_sun
  if t<10.74:record_sun(c,t,record)
  else:shooting(c,t)
 elif t<15.71:
  from jingwei import crossing
  crossing(c,t)
 elif t<18.52:flood(c,t)
 else:
  from origin_relay import relay
  relay(c,t)
