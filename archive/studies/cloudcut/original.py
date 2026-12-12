from pathlib import Path
import sys
import hashlib
import json
source=Path('work')/sys.argv[1]
sys.path.insert(0,str(source))
import film
render=film.factory(1920,1080)
first,last=(186,214)
digests={str(i):hashlib.sha256(render(i)).hexdigest() for i in range(first,last)}
if sys.argv[1]=='运河风雷':
 dest=Path(__file__).parent/'original.json'
 dest.write_text(json.dumps(digests),encoding='utf8')
else:
 orig=json.loads((Path(__file__).parent/'original.json').read_text())
 print('matched',sum(int(digests[key]==orig[key]) for key in orig),'of',len(orig))
 print('different frames',[int(i) for i in orig if orig[i]!=digests[i]])
print(digests['186'],digests['205'],digests['213'])
