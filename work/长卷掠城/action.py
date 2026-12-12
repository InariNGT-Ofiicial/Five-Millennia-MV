"""Match the pressure of the brush to the towline. The whole scene uses the 30 fps score."""
from ink import *
from chronicle import map_scene,caption_jin,roll
from palace import opening
from verses import exam,redcut
from river import canal
from shore import haul
from swift import swift
from titan import burden
from refrain import memory,goldleaf,glint
def opening_hit(c,n,big=True):
 opening(c,n,big)
 if big:
  goldleaf(c,n,31,237,1.68)
  goldleaf(c,n,61,92,.69,63)
  if 25<n<46:
   glint(c,796,349,301*bell(n-31,2.85)+.01,W)
  if n<34 or n>68:
   sc=(1-S(n,9,33)) if n<34 else S(n,66,91)
   # Black wind-driven dust at the front edge, well below the man's face.
   for j in range(20):
    u=sin(27*j+n*.249)
    stroke(c,'120f1a',(800+844*u,916-95*sc),(810+955*u-331,924-195*sc),16*sc+.2,0,.35)
def braid(c,n,big=True):
 # Draw the four fibres on the actual Bezier of the lower horizontal stroke.
 u=lin(n-232,0,47);v=lin(n,267,278);p=S(n,269,279)
 if n<269 or n>283:return
 a=lin(n,268,278)
 op=(1-S(n,278,283))*S(n,268,274)
 with at(c,124-20*S(u,.8,1),46+9*u,.858+.075*u,-.054):
  points=[]
  for j in range(245):
   q=j*a/244;r=1-q
   x=95*r**3+870*q*r*r+2952*q*q*r+1829*q**3
   y=528*r**3+1521*q*r*r+1194*q*q*r+505*q**3
   points.append((x,y))
  thickness=4+19*p
  line(c,K,thickness+7,points,op)
  line(c,'9b4d20',thickness,points,op)
  for i in range(3):
   q=[]
   for x,y in points:q.append((x,y+sin(x*.102+i*TAU/3+n*.21)*thickness*.36))
   line(c,[W,Y,'612d1d'][i],thickness*.182,q,op)
  for j in range(0,len(points),3):
   x,y=points[j]
   stroke(c,'402019',(x-4,y+thickness*.48),(x+6,y-thickness*.42),2.84,.71,op)
  if n<278:glint(c,*points[-1],12+42*p)
def writing(c,n,big=True):
 exam(c,n)
 braid(c,n,big)
def show(c,n,big=True):
 if n<92:opening_hit(c,n,big)
 elif n<146:
  # The eyes close and the tear forms while the mother is still in view.
  # Ease only the end of her movement, leaving the entrance and the cut intact.
  memory(c,n+23*S(n,109,145),big)
 elif n<186:map_scene(c,n)
 elif n<232:
  (swift if big else canal)(c,n)
 elif n<279:writing(c,n,big)
 elif n>=363 and big:burden(c,n)
 else:
  haul(c,min(n,373),big)
  if big:goldleaf(c,n,280,114,1.1,659)
 if n<130:caption_jin(c,n)
 if 293<n<363:roll(c,n)
 if 85<n<100:redcut(c,n)
 if big and 227<n<235:
  u=lin(n,227,235)
  # An imperial red banner crosses a sunlit field of paper.
  with at(c,-761+3613*u,190,1,.27):
   streamer(c,0,-282,1310,427,n/30,'ac271a',1,88)
   streamer(c,0,57,1383,71,n/30,'eb662d',3,-21)
