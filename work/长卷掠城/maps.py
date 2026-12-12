"""Full-frame map plates for the offline companion. Both share the same camera."""
from atlas import surface, march, waterway, inscription, letters, BASE

OUT=BASE.parents[1]/'outputs'/'上下五千年·典籍版'

if __name__=='__main__':
 OUT.mkdir(parents=True,exist_ok=True)
 for name in ('南渡','通渠'):
  f,c=surface(1920,1080)
  if name=='南渡':
   march(c,88)
   inscription(c,'永嘉','南渡','',1353,164,1)
  else:
   waterway(c,205)
   inscription(c,'隋','大业元年','',165,368,1)
   letters(c,'605年',160,632,37,'ffe2ac',1,space=.66,edge=3)
  f.write_to_png(str(OUT/(name+'.png')))
