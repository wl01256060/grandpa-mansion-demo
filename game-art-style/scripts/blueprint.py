import argparse,json,math,re
from pathlib import Path
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parents[1]
S=json.loads((ROOT/'references/scale.json').read_text())
SURF=dict(sink='sink',counter='counter',stove='counter',dining4='dining',dining6='dining',chair='chair',armchair='chair',office_chair='chair',sofa2='sofa',sofa3='sofa',hospital_bed='mattress',single_bed='mattress',double_bed='mattress',luxury_bed='mattress',desk='desk',large_desk='desk')
def load(p):
 im=Image.open(p).convert('RGBA'); b=im.getchannel('A').getbbox()
 if not b: raise ValueError('empty alpha')
 return im.crop(b),b
def dump(p,v): p.write_text(json.dumps(v,ensure_ascii=False,indent=2),encoding='utf-8')
def ratio(w,h):
 return min([(1,1),(2,3),(3,2),(3,4),(4,3),(9,16),(16,9)],key=lambda r:abs(math.log((w+32)/(h+32)/(r[0]/r[1]))))
def guide(out,id,w,h,player=None,surface=None,footprint=None,bands=None,grid=False):
 if not re.fullmatch(r'[A-Za-z0-9_-]+',id): raise ValueError('unsafe id')
 x=32+(player.width+32 if player else 0); base=max(h,player.height if player else 0)+40
 W=x+w+80; H=base+40+(footprint[1]+32 if footprint else 0)
 im=Image.new('RGBA',(W,H),'#eee8dc'); d=ImageDraw.Draw(im)
 for y in range(base,20,-64): d.line((8,y,W-8,y),fill='#d4cbbd')
 for gx in range(x,W-8,64): d.line((gx,20,gx,base),fill='#d4cbbd')
 d.line((8,base,W-8,base),fill='#655b50'); d.rectangle((x,base-h,x+w-1,base-1),outline='#177b84',width=1)
 if player: im.alpha_composite(player,(16,base-player.height))
 if surface is not None: d.line((x,base-surface,x+w,base-surface),fill='#ce8534'); d.text((x+w+3,base-surface),str(surface),fill='#875018')
 if bands:
  y=base-h
  for label,n in bands:
   d.line((x,y,x+w,y),fill='#177b84'); d.text((x+3,y+2),f'{label} {n}',fill='#333333'); y+=n
 if grid:
  for gx in range(x+64,x+w,64): d.line((gx,base-h,gx,base),fill='#177b84')
  for gy in range(base-h+64,base,64): d.line((x,gy,x+w,gy),fill='#177b84')
 if footprint:
  fw,fh=footprint; d.text((8,base+18),'Footprint (plan view)',fill='#333333'); d.rectangle((8,base+34,8+fw-1,base+34+fh-1),outline='#177b84')
 d.text((8,8),f'{id} | {w} x {h} native px',fill='#333333'); im.save(out/f'{id}.png'); im.resize((W*2,H*2),Image.Resampling.NEAREST).save(out/f'{id}_2x.png')
 a,b=ratio(w,h)
 return dict(id=id,target=[w,h],target_rect_1x=[x,base-h,w,h],target_rect_2x=[x*2,(base-h)*2,w*2,h*2],surface_target=surface,surface_ratio_pct=round(surface/h*100,2) if surface is not None else None,footprint=footprint,recommended_canvas_ratio=f'{a}:{b}',safe_margin_native=16,guide_image_2x=f'{id}_2x.png')
def main():
 p=argparse.ArgumentParser();p.add_argument('kind',choices=['character','architecture','tile']);p.add_argument('output');p.add_argument('--type',default='wall');p.add_argument('--width',type=int);a=p.parse_args();out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
 bands=None
 if a.kind=='character':
  h=S['character']['adult_height'];w=a.width or S['character']['width'][0]; assert S['character']['width'][0]<=w<=S['character']['width'][1]; bands=[('head',S['character']['standard_head']),('body',h-S['character']['standard_head'])]
 elif a.kind=='tile': w=h=S['grid'][0]*2
 else:
  w,h=S['architecture'][a.type]; q=S['architecture']; bands=[('trim',q['top_trim']),('paper',q['main_wall_height']),('panel',q['wainscot_height']-q['baseboard']),('base',q['baseboard'])] if a.type in ('wall','patterned_wall') else None
 r=guide(out,a.kind+'-'+(a.type if a.kind=='architecture' else 'guide'),w,h,bands=bands,grid=a.kind=='tile');r['kind']=a.kind;dump(out/'blueprint-plan.json',r)
if __name__=='__main__':main()
