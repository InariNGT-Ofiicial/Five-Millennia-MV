from westwind import plains,begging,press
def draw(c,t):
 if t<204.50:plains(c,t)
 elif t<207.73:begging(c,t)
 elif t<210.88:press(c,t)
 elif t<229.40:
  from passes import episode
  episode(c,t)
 else:
  from tide import episode
  episode(c,t)
