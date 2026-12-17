import argparse,json
from pathlib import Path
from PIL import Image

def build(items,output,width=512,gap=6,allow_candidates=False):
    if gap<6:raise ValueError('gap must be >=6')
    x=y=gap; row=0; placed=[]; ids=set()
    for item in items:
        if item['id'] in ids:raise ValueError('duplicate id')
        ids.add(item['id'])
        if item.get('approval')!='APPROVED' and not allow_candidates:raise ValueError('unapproved asset')
        im=Image.open(item['path']).convert('RGBA'); w,h=im.size
        if w+2*gap>width:raise ValueError('asset too wide')
        if x+w+gap>width:x=gap;y+=row+gap;row=0
        placed.append((item,im,x,y));x+=w+gap;row=max(row,h)
    atlas=Image.new('RGBA',(width,y+row+gap)); records=[]
    for item,im,x,y in placed:
        atlas.paste(im,(x,y));records.append(dict(id=item['id'],rect=[x,y,im.width,im.height],pivot=item.get('pivot'),offset=item.get('offset'),approval=item.get('approval')))
    for item,im,x,y in placed:assert atlas.crop((x,y,x+im.width,y+im.height)).tobytes()==im.tobytes()
    atlas.save(output);data=dict(status='PASS',candidate_test=allow_candidates,gap=gap,rotation=False,scale=1,entries=records);Path(str(output)+'.json').write_text(json.dumps(data,indent=2));return data
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('manifest');p.add_argument('output');p.add_argument('--width',type=int,default=512);p.add_argument('--allow-candidates',action='store_true');a=p.parse_args();print(json.dumps(build(json.loads(Path(a.manifest).read_text()),a.output,a.width,allow_candidates=a.allow_candidates),indent=2))
