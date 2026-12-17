import argparse,json
from pathlib import Path
from PIL import Image

def assemble(layout,output):
    out=Image.new('RGBA',tuple(layout['canvas']));records=[]
    for obj in sorted(layout['objects'],key=lambda x:(x.get('layer',0),x.get('sort_y',0))):
        im=Image.open(obj['path']).convert('RGBA');x,y=obj['xy'];
        if type(x)!=int or type(y)!=int or obj.get('scale',1)!=1:raise ValueError('native integer positions only')
        if x<0 or y<0 or x+im.width>out.width or y+im.height>out.height:raise ValueError('out of bounds: '+obj['path'])
        out.alpha_composite(im,(x,y));records.append(dict(path=obj['path'],xy=[x,y],size=list(im.size)))
    out.save(output)
    for z in (2,4):out.resize((out.width*z,out.height*z),Image.Resampling.NEAREST).save(str(Path(output).with_suffix(''))+f'_{z}x.png')
    return dict(status='PASS',canvas=list(out.size),scale=1,placements=records,note='Compositing only; collisions, interactions and lighting not tested.')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('layout');p.add_argument('output');a=p.parse_args();print(json.dumps(assemble(json.loads(Path(a.layout).read_text()),a.output),indent=2))
