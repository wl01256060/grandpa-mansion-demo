import argparse,json
from PIL import Image
from pathlib import Path
S=json.loads((Path(__file__).resolve().parents[1]/'references/scale.json').read_text())

def check(path,output,kind='floor',other=None,historical=False):
    a=Image.open(path).convert('RGBA'); b=Image.open(other).convert('RGBA') if other else a; target=tuple(S['architecture']['floor' if kind=='floor' else 'wall']) if not historical or kind=='floor' else (64,192); w,h=a.size
    if a.size!=target or b.size!=target:return dict(status='FAIL',size=a.size,expected=target)
    def diff(p,q):return sum(abs(p[i]-q[i]) for i in range(3))/3
    horizontal=sum(diff(a.getpixel((w-1,y)),b.getpixel((0,y))) for y in range(h))/h
    vertical=sum(diff(a.getpixel((x,h-1)),b.getpixel((x,0))) for x in range(w))/w if kind=='floor' else None
    n,m=(16,16) if kind=='floor' else (4,1); out=Image.new('RGBA',(w*n,h*m))
    for y in range(m):
        for x in range(n):out.paste(a if (x+y)%2==0 else b,(x*w,y*h))
    out.save(output);opaque=all(i.getchannel('A').getextrema()==(255,255) for i in (a,b));return dict(status='REVIEW' if opaque else 'FAIL',horizontal_mean_rgb_jump=horizontal,vertical_mean_rgb_jump=vertical,opaque=opaque,variants=2 if other else 1,preview=str(output),note='Seam metric is diagnostic; visually review phase and continuity; multi-variant validation pending unless all relevant pairs tested.')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('path');p.add_argument('output');p.add_argument('--kind',choices=['floor','wall'],default='floor');p.add_argument('--other');a=p.parse_args();print(json.dumps(check(a.path,a.output,a.kind,a.other),indent=2))
