import argparse,json
from blueprint import guide, dump, SURF
from pathlib import Path
from PIL import Image,ImageDraw
P=argparse.ArgumentParser();P.add_argument('manifest');P.add_argument('output');P.add_argument('--mode',choices=['pregen','verify'],default='verify');a=P.parse_args()
p=Path(a.manifest); m=json.loads(p.read_text()); s=json.loads((Path(__file__).resolve().parent.parent/'references/scale.json').read_text()); out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
def load(path):
 im=Image.open(p.parent/path).convert('RGBA'); box=im.getchannel('A').getbbox();
 if not box: raise ValueError('empty alpha')
 return im.crop(box),box
player,_=load(m['player']); rows=[]; imgs=[]
if not m['furniture'] or len({e['id'] for e in m['furniture']})!=len(m['furniture']): raise SystemExit(2)
if a.mode=='pregen':
 if player.height!=s['character']['adult_height']: raise SystemExit(2)
 for e in m['furniture']:
  spec=s['furniture'][e['type']]; r=guide(out,e['id'],*spec['visible'],player=player,surface=s['interaction_heights'].get(SURF.get(e['type'])),footprint=spec.get('footprint'));r.update(type=e['type'],tolerance=spec['tolerance']);rows.append(r)
 dump(out/'pregen_scale_plan.json',{'mode':'PREGEN_BLUEPRINT','assets':rows,'player_height':player.height});raise SystemExit(0)
if any(not e.get('path') or not (p.parent/e['path']).is_file() for e in m['furniture']):
 dump(out/'furniture_scale_report.json',{'mode':'VERIFY','production_gate':'BLOCKED','assets':[]});raise SystemExit(2)
for e in m['furniture']:
 im,b=load(e['path']); spec=s['furniture'][e['type']]; target=spec['visible']; tol=spec['tolerance']; dim=all(abs(x-y)<=tol for x,y in zip(im.size,target)); key={'sink':'sink','counter':'counter','stove':'counter','dining4':'dining','dining6':'dining','chair':'chair','armchair':'chair','sofa2':'sofa','sofa3':'sofa','hospital_bed':'mattress','single_bed':'mattress','double_bed':'mattress','luxury_bed':'mattress','desk':'desk','large_desk':'desk'}.get(e['type']); h=s['interaction_heights'].get(key); y=e.get('surface_y'); actual=im.height-y if isinstance(y,int) and 0<=y<im.height else None; surface='N/A' if h is None else 'NOT TESTED' if actual is None else 'PASS' if abs(actual-h)<=4 else 'FAIL'; status='FAIL' if not dim or surface=='FAIL' else 'REVIEW' if surface=='NOT TESTED' else 'PASS'; rows.append(dict(id=e['id'],type=e['type'],visible=list(im.size),target=target,bbox=b,dimension='PASS' if dim else 'FAIL',surface_target=h,surface_actual=actual,surface_status=surface,status=status));imgs.append(im)
W=max(360,player.width+max(max(im.width,r['target'][0]) for im,r in zip(imgs,rows))+100); H=max(260,player.height+65,max(max(im.height,r['target'][1])+65 for im,r in zip(imgs,rows))); sheet=Image.new('RGBA',(W*2,H*((len(rows)+1)//2)), '#ece6d9');d=ImageDraw.Draw(sheet)
for i,(r,im) in enumerate(zip(rows,imgs)):
 x=(i%2)*W;y=(i//2)*H;base=y+H-42; fx=x+player.width+45
 d.line((x+10,base,x+W-10,base),fill='#61594d');sheet.alpha_composite(player,(x+20,base-player.height));sheet.alpha_composite(im,(fx,base-im.height));tw,th=r['target'];d.rectangle((fx,base-th,fx+tw-1,base-1),outline='#177b84',width=1)
 if r['surface_target'] is not None:d.line((fx,base-r['surface_target'],fx+tw,base-r['surface_target']),fill='#ce8534',width=1)
 d.text((x+10,y+8),f"{r['id']}  {r['status']}   actual {im.width}x{im.height} / target {tw}x{th}",fill='#342d25');d.text((x+10,base+8),f"Adult {player.height}px | Surface: {r['surface_actual']} / {r['surface_target']} ({r['surface_status']})",fill='#342d25')
sheet.save(out/'furniture_scale_sheet.png');sheet.resize((sheet.width*2,sheet.height*2),Image.Resampling.NEAREST).save(out/'furniture_scale_sheet_2x.png');report={'mode':'VERIFY','player_height':player.height,'player_status':'PASS' if player.height==s['character']['adult_height'] else 'FAIL','assets':rows,'production_gate':'PASS' if player.height==s['character']['adult_height'] and all(r['status']=='PASS' for r in rows) else 'BLOCKED','note':'Surface coordinates must be manually measured on tight alpha bbox; visual approval and other QA remain mandatory.'};(out/'furniture_scale_report.json').write_text(json.dumps(report,indent=2));print(report['production_gate']);raise SystemExit(0 if report['production_gate']=='PASS' else 2)
