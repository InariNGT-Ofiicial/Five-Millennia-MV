from pathlib import Path
import json, os
import numpy as np
from PIL import Image
BASE=Path(__file__).resolve().parent
CACHE=Path(os.environ.get('CANAL_WORK',r'render/history/canal'))
STAGE=CACHE/'depth-small'
ASSETS=BASE/'美术'
OUT=BASE.parents[1]/'outputs'/'运河样片'
CACHE.mkdir(parents=True,exist_ok=True)
OUT.mkdir(parents=True,exist_ok=True)
START=122.48
END=134.855
FPS=30
COUNT=387
W,H=1920,1080
# First frame of each shot on the song clock. End of the score rings over the final held image.
CUTS=[122.48,123.85,125.533,127.105,128.677,129.43,129.83,130.223,131.766,132.52,133.35,START+COUNT/FPS]
FRAMES=[round((t-START)*FPS) for t in CUTS]
def photos():
    # Texture coordinates within the original contact sheets. The originals stay byte for byte intact.
    with Image.open(ASSETS/'离乱.png') as f: a=np.array(f.convert('RGB'))
    with Image.open(ASSETS/'舟与人.png') as f: b=np.array(f.convert('RGB'))
    with Image.open(ASSETS/'金线.png') as f: c=np.array(f.convert('RGB'))
    return [np.ascontiguousarray(x) for x in [a[3:467,3:833],a[3:467,839:-3],a[474:-3,3:833],a[474:-3,839:-3],c[3:464,3:-3],c[470:930,3:-3],b[3:467,3:833],b[3:467,839:-3],b[474:-3,3:833],b[474:-3,839:-3],c[938:-3,3:-3]]]
if __name__=='__main__':
    import onnxruntime as ort
    so=ort.SessionOptions()
    so.intra_op_num_threads=6
    so.inter_op_num_threads=1
    sess=ort.InferenceSession(str(STAGE/'model.q.onnx'),providers=['CPUExecutionProvider'],sess_options=so)
    ip=sess.get_inputs()[0]
    print(ip.name,ip.shape)
    cfg=json.loads((STAGE/'preprocessor_config.json').read_text())
    for i,img in enumerate(photos()):
        h,w=img.shape[:2]
        if isinstance(ip.shape[2],int):wh=ip.shape[3],ip.shape[2]
        else: wh=round(w/h*26)*14,26*14
        arr=np.asarray(Image.fromarray(img).resize(wh,Image.Resampling.BICUBIC),np.float32)
        v=((arr/255-np.array(cfg['image_mean']))/np.array(cfg['image_std'])).transpose(2,0,1)[None].astype('float32')
        dep=sess.run(None,{ip.name:v})[0].squeeze()
        lo,hi=np.percentile(dep,[.4,99.8])
        ds=np.clip((dep-lo)/(hi-lo),0,1)
        np.save(ASSETS/f'range{i:02d}.npy',ds.astype(np.float16))
        print(i,wh,dep.shape,round(lo,2),round(hi,2),flush=True)
