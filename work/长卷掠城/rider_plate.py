"""An editable transparent SVG snapshot from any frame along the ride."""
from epic import OUT
from rush import *
from xml.etree import ElementTree as ET

def export_svg(target,frame=5150):
 f=cairo.SVGSurface(str(target),1600,900)
 f.set_document_unit(cairo.SVG_UNIT_PX)
 c=cairo.Context(f)
 c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_join(cairo.LINE_JOIN_ROUND)
 outrider(c,frame/30,isolated=True)
 f.finish()
 data=target.read_text('utf8')
 k=data.index('>',data.index('<svg'))+1
 data=data[:k]+'\n<title>无名骑将</title><desc>长安段独立矢量稿，正片第 %d 帧，自 0 起算。</desc>'%frame+data[k:]
 tree=ET.fromstring(data)
 assert len(tree.findall('.//{*}path'))>350
 assert not tree.findall('.//{*}image')
 target.write_text(data,encoding='utf8')
 print(target.name,len(tree.findall('.//{*}path')),'paths')

if __name__=='__main__':
 export_svg(OUT/'无名骑将.svg',int(sys.argv[1]) if len(sys.argv)>1 else 5150)
