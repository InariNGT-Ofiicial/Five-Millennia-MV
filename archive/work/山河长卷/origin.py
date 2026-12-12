"""First chapter of the continuous film; t is absolute seconds."""
from origin_dawn import *
def draw(c,t):
 if t<3.10:title(c,t)
 elif t<4.91:
  split(c,t)
  if t<3.38:
   c.push_group();title(c,t);c.pop_group_to_source();c.paint_with_alpha(1-S(t,3.09,3.37))
 elif t<6.46:sculpt(c,t)
 elif t<9.37:sands(c,t)
 elif t<10.74:record(c,t)
 elif t<12.37:shooting(c,t)
 elif t<15.71:crossing(c,t)
 elif t<18.52:flood(c,t)
 else:
  from origin_relay import relay
  relay(c,t)
