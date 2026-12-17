import json,os
from pathlib import Path
from PIL import Image
from validate_dimensions import check as dims
from validate_alpha import check as alpha
from analyze_pixel_style import analyze
from validate_tiles import check as tiles
from build_atlas import build
from assemble_scene import assemble
ROOT=Path(__file__).resolve().parents[1];os.chdir(ROOT); dest=Path('assets/calibration'); dest.mkdir(exist_ok=True)
items=json.loads((dest/'manifest.json').read_text()); report={'status':'HISTORICAL_192PX_CANDIDATE','assets':[],'cross_account':'NOT TESTED','engine':'NOT TESTED'}
for item in items:
    i=item['id']; p=item['path']; d=dims(p,item['target'],item['tolerance']); a=alpha(p,'tile' if i in ('floor','wall') else 'body'); raw=alpha(item['source'],'tile' if i in ('floor','wall') else 'body'); row=dict(id=i,dimensions=d,alpha=a,raw_alpha=raw,pixel_style=analyze(p),art='REVIEW',projection='REVIEW' if i not in ('floor','wall') else 'N/A',head_ratio='NOT TESTED' if i in ('male','female') else 'N/A');
    if i in ('male','female'):row['width_reference']={'actual':d['actual'][0],'range':[64,84],'status':'REVIEW' if not 64<=d['actual'][0]<=84 else 'PASS'}
    if i in ('floor','wall'):row['tile']=tiles(p,dest/(i+'_repeat.png'),i,historical=True)
    report['assets'].append(row)
report['atlas']=build(items,dest/'candidate_atlas.png',allow_candidates=True)
paths={i['id']:i['path'] for i in items}; objects=[]
for x in range(10):
    objects.append(dict(path=paths['wall'],xy=[64*x,0],layer=0))
    for y in range(6):objects.append(dict(path=paths['floor'],xy=[64*x,192+64*y],layer=0))
for i,x,y in [('bookcase',32,220),('sofa',375,274),('desk',90,420),('male',265,400),('female',440,480)]:
    w,h=Image.open(paths[i]).size;objects.append(dict(path=paths[i],xy=[x,y-h],layer=1,sort_y=y))
layout=dict(canvas=[640,576],objects=objects,status='CANDIDATE_TEST');(dest/'scene-layout.json').write_text(json.dumps(layout,indent=2));report['assembly']=assemble(layout,dest/'room_1x.png');(dest/'report.json').write_text(json.dumps(report,indent=2));print([(r['id'],r['dimensions']['actual'],r['dimensions']['status'],r['alpha']['status']) for r in report['assets']]);print('Atlas:',report['atlas']['status'],'Assembly:',report['assembly']['status'])
