from pathlib import Path
import sys
from PIL import Image,ImageDraw
import emcheck as lab
import tide
out=Path(__file__).parent
samples=[54.42,58.63,61.6,65.95,67.87,69.06,70.76,73.92,76.02,82.54,85.32,87.15,92.12,94.15,98.41,107.69,109.71,113.96,119.23,230.97,235.84,238.3,243.61,246.55]
grid=Image.new('RGB',(4*384,6*218),'#051922')
for i,t in enumerate(samples):
 if t>220:lab.empires=tide
 pic=lab.frame(t,768,432).resize((383,216),Image.Resampling.LANCZOS)
 ctx=ImageDraw.Draw(pic)
 ctx.text((8,194),str(t),fill='#eee5be',stroke_width=1,stroke_fill='#0a1b20')
 grid.paste(pic,((i%4)*384,(i//4)*218))
grid.save(out/'revision_all.jpg',quality=94)
