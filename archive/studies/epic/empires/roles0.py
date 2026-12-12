from pathlib import Path
from PIL import Image,ImageDraw
import emcheck as src
frames=[1660,1769,1770,1773,1774,1823,1849,1876,2042,2082,2105,2137,2283,2755,2840]
w=486;h=w*9//16;n=3
full=Image.new('RGB',(w*n,(h+2)*((len(frames)+n-1)//n)),'#1f211e')
for i,f in enumerate(frames):
 shot=src.frame(f/30,1280,720).resize((w,h),Image.Resampling.LANCZOS)
 ImageDraw.Draw(shot).text((4,h-23),str(f),fill='#f7edcf',stroke_width=1,stroke_fill='black',size=16)
 full.paste(shot,((i%n)*w,(i//n)*(h+2)))
full.save(Path(__file__).with_name('roles0.jpg'),quality=94)
