import argparse,json,hashlib
from pathlib import Path
from blueprint import ROOT,S,dump
from PIL import Image
p=argparse.ArgumentParser();p.add_argument('plan');p.add_argument('profile');p.add_argument('output');p.add_argument('--id');a=p.parse_args();out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
plan=Path(a.plan);r=json.loads(plan.read_text());r=next(x for x in r['assets'] if x['id']==a.id) if 'assets' in r else r
profile=json.loads(Path(a.profile).read_text());index={x['id']:x for x in json.loads((ROOT/'references/reference-index.json').read_text())};refs=[]
def add(path,role):
 refs.append(dict(path=str(path.resolve()),role=role,sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
add(plan.parent/r['guide_image_2x'],'geometry_blueprint')
for i,e in enumerate(profile.get('references',[])):
 q=index[e['id']];role=e['role'];assert role in q['allowed_reference_roles'];src=ROOT/q['path']
 if role in ('style','material'):
  box=e['crop'];im=Image.open(src);assert len(box)==4 and 0<=box[0]<box[2]<=im.width and 0<=box[1]<box[3]<=im.height
  dst=out/f'reference-{i}.png';im.crop(box).save(dst);src=dst
 add(src,role)
w,h=r['target']; prompt='\n\n'.join(['1 Core Style: high-detail retro pixel art, native pixel clusters, crisp 1px outlines, 3-5 main material tones, soft upper-left light, 30-degree orthographic art convention.',f'2 Technical: visible {w} x {h} native px; grid {S["grid"]}; footprint {r.get("footprint")}; surface image height {r.get("surface_target")} px ({r.get("surface_ratio_pct")} percent); suggested canvas {r["recommended_canvas_ratio"]}; safe margin 16 native px; no stretching.', '3 Visual Reference: '+ '; '.join(f'{Path(x["path"]).name}: {x["role"]} only' for x in refs), '4 Scene Style: '+profile['scene_style'], '5 Asset Design: '+profile['design'], '6 Negative Rules: no reference character, guide lines, text, perspective, blur, extra objects or baked ground shadow. Architecture tiles may be opaque; other sprites isolated.'])
(out/'generation-prompt.txt').write_text(prompt,encoding='utf-8');dump(out/'reference-bundle.json',{'planned':refs,'actual':None});dump(out/'generation-plan.json',{'blueprint':r,'canvas_ratio_advisory':True,'tool_status':'NOT_TESTED'});dump(out/'generation-log.json',{'status':'NOT_TESTED','actual_references':None})
