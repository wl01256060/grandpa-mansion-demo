"""Compose native opaque wall modules without resampling."""
import argparse,json
from pathlib import Path
from PIL import Image

def compose(source,output):
    source,output=Path(source),Path(output)
    a=json.loads((Path(__file__).resolve().parents[1]/'references/scale.json').read_text())['architecture']
    w,h=a['wall']; pw,ph=a['patterned_wall']; t=a['top_trim']; m=a['main_wall_height']; b=a['baseboard']; p=a['wainscot_height']-b
    if t+m+p+b!=h or ph!=h or pw%w: raise ValueError('Inconsistent scale')
    def load(name,size):
        im=Image.open(source/(name+'.png')).convert('RGBA')
        if im.size!=size or im.getchannel('A').getextrema()!=(255,255): raise ValueError(f'{name}: expected opaque {size}')
        return im
    bands=[(load('trim',(w,t)),0),(load('panel',(w,p)),t+m),(load('baseboard',(w,b)),h-b)]
    output.mkdir(parents=True,exist_ok=True)
    for name,width in [('standard',w),('pattern',pw)]:
        im=Image.new('RGBA',(width,h)); im.paste(load('paper-'+name,(width,m)),(0,t))
        for band,y in bands:
            for x in range(0,width,w): im.paste(band,(x,y))
        im.save(output/('wall-'+name+'.png'))
    return {'status':'PASS','scope':'native dimensions, opacity, identical shared bands by construction; visual review required'}
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('source'); p.add_argument('output'); a=p.parse_args(); print(json.dumps(compose(a.source,a.output)))
