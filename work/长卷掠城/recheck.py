"""A cold process checks the finished sources against the original raw frame digests."""
from epic import *
def worker(group):
 render=engine(group)
 results=[]
 for name,g,start,end in reversed(PARTS):
  if g!=group or not (PIECES/(name+'.json')).exists():continue
  meta=json.loads((PIECES/(name+'.json')).read_text())
  framehash=meta['hash'];bad=[]
  for n,ref in list(framehash.items())[::-1]:
   if hashlib.sha256(render(int(n))).hexdigest()!=ref:bad.append(n)
  results.append([name,len(framehash),bad])
 print(group,results,flush=True)
 (TMP/(group+'-check.json')).write_text(json.dumps(results))
if __name__=='__main__':
 if 'group' in sys.argv:worker(sys.argv[-1])
 else:
  def task(g):
   subprocess.run([sys.executable,'-B','-X','utf8',__file__,'group',g],check=True)
  with ThreadPoolExecutor(4) as pool:list(pool.map(task,sys.argv[1:] or sorted(set(g for _,g,_,_ in PARTS))))
