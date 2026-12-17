import argparse,json
from PIL import Image

def check(path,kind='body'):
    with Image.open(path) as im:
        hist=im.convert('RGBA').getchannel('A').histogram(); partial=sum(hist[1:255]); ok=im.format=='PNG' and im.mode=='RGBA' and (kind=='fx' or (kind=='tile' and hist[255]==im.width*im.height) or (kind=='body' and partial==0 and hist[0]>0 and hist[255]>0) or (kind=='shadow' and hist[77]>0 and sum(hist)-hist[0]-hist[77]==0 and all(p[:3]==(0,0,0) for p in im.getdata() if p[3])))
        return dict(status='PASS' if ok else 'FAIL',mode=im.mode,transparent=hist[0],opaque=hist[255],partial=partial,kind=kind)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('path');p.add_argument('--kind',choices=['body','tile','fx','shadow'],default='body');a=p.parse_args();print(json.dumps(check(a.path,a.kind),indent=2))
