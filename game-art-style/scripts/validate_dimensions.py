import argparse,json
from PIL import Image

def check(path,target,tolerance=0):
    with Image.open(path) as im:
        box=im.convert('RGBA').getchannel('A').getbbox(); actual=[box[2]-box[0],box[3]-box[1]] if box else [0,0]
        return dict(canvas=list(im.size),bbox=box,actual=actual,target=target,tolerance=tolerance,status='PASS' if box and all(t is None or abs(a-t)<=tolerance for a,t in zip(actual,target)) else 'FAIL')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('path');p.add_argument('width',type=int);p.add_argument('height',type=int);p.add_argument('--tolerance',type=int,default=0);a=p.parse_args();print(json.dumps(check(a.path,[a.width or None,a.height or None],a.tolerance),indent=2))
