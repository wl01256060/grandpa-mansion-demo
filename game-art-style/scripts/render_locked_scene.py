"""Render all scene views from one locked layout. Technical consistency, not art approval."""
import argparse, hashlib, json
from pathlib import Path
from PIL import Image, ImageDraw

S=json.loads((Path(__file__).resolve().parents[1]/'references/scale.json').read_text())
T=S['grid'][0]; WALL=S['wall_height']; G=S['gameplay']

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def ints(v,n): return isinstance(v,list) and len(v)==n and all(type(x)==int for x in v)
def render(path,out):
    path=Path(path); out=Path(out); out.mkdir(parents=True,exist_ok=True)
    d=json.loads(path.read_text()); W,H=d['canvas']; f=d['floor']; gx,gy=f['xy']; cols,rows=f['grid']; tw,th=f['tile']
    if not ints(d['canvas'],2) or min(W,H)<=0 or [tw,th]!=S['grid'] or d['wall_height']!=WALL or gy!=WALL or gx<0 or gx+cols*T>W or gy+rows*T>H: raise ValueError('invalid native canvas/grid')
    if d['camera']!={'screen':G['screen'],'zoom':G['zoom']}: raise ValueError('camera mismatch')
    scene=Image.new('RGBA',(W,H),(0,0,0,0)); marks=[]; seen=set(); records=[]; missing=[]; failures=[]; players=[]
    for o in sorted(d['objects'],key=lambda o:(o['layer'],o['sort_y'])):
        i=o['id']; xy=o['xy']; target=o['target_visible']; pivot=o['pivot']; anchor=o['anchor'];
        if i in seen or not ints(xy,2) or not ints(target,2) or min(target)<=0 or not ints(pivot,2) or not ints(anchor,2) or anchor!=[xy[0]+pivot[0],xy[1]+pivot[1]] or o.get('scale',1)!=1: raise ValueError('bad id/geometry/anchor '+i)
        seen.add(i); x,y=xy
        if o.get('path'):
            p=path.parent/o['path']; im=Image.open(p).convert('RGBA'); b=im.getbbox();
            if not b: raise ValueError('empty sprite '+i)
            if o.get('canvas')!=list(im.size) or o.get('visible_bbox')!=[b[0],b[1],b[2]-b[0],b[3]-b[1]]: raise ValueError('declared image geometry mismatch '+i)
            size=[b[2]-b[0],b[3]-b[1]]; rect=[x+b[0],y+b[1],*size]
            if x<0 or y<0 or x+im.width>W or y+im.height>H: raise ValueError('out of canvas '+i)
            scene.alpha_composite(im,(x,y)); digest=sha(p)
            if any(abs(a-b)>o.get('tolerance',0) for a,b in zip(size,target)): failures.append(i)
            if o.get('role')=='player': players.append(size[1])
        else:
            rect=[x,y,*target]; digest=None; missing.append(i)
            if x<0 or y<0 or x+target[0]>W or y+target[1]>H: raise ValueError('placeholder outside canvas '+i)
        records.append(dict(id=i,xy=xy,visible_rect=rect,sha256=digest,path=str((path.parent/o['path']).resolve()) if o.get('path') else None,layer=o['layer'],sort_y=o['sort_y']))
        if o.get('role') not in ('architecture','ground','background'): marks.append((o,rect))
    if players!=[S['character']['adult_height']]: failures.append('player_visible_height_or_count')
    grid=scene.copy(); dr=ImageDraw.Draw(grid,'RGBA')
    # Draw on transparent overlay to preserve original opacity.
    lines=Image.new('RGBA',scene.size); ld=ImageDraw.Draw(lines)
    for x in range(gx,gx+cols*T+1,T): ld.line((min(x,W-1),gy,min(x,W-1),min(H-1,gy+rows*T)),fill=(255,255,255,110))
    for y in range(gy,gy+rows*T+1,T): ld.line((gx,min(y,H-1),min(W-1,gx+cols*T),min(y,H-1)),fill=(255,255,255,110))
    grid=Image.alpha_composite(scene,lines)
    overlay=grid.copy(); pen=ImageDraw.Draw(overlay)
    blueprint=Image.new('RGBA',scene.size,'#eee5d4'); bd=ImageDraw.Draw(blueprint); bd.rectangle((0,0,W-1,gy-1),fill='#cdbfa8'); blueprint=Image.alpha_composite(blueprint,lines); bd=ImageDraw.Draw(blueprint)
    for o,r in marks:
        x,y,w,h=r; box=(x,y,x+w-1,y+h-1)
        for draw in (pen,bd):
            if draw is bd: draw.rectangle(box,fill='#ead2ab')
            draw.rectangle(box,outline='#367da3',width=1); draw.text((x+2,y+2),o['id'],fill='#173c58',stroke_width=1,stroke_fill='#fff2df')
            c=o.get('collider');
            if c is not None:
                if not ints(c,4) or min(c[2:])<=0 or c[0]<0 or c[1]<gy or c[0]+c[2]>W or c[1]+c[3]>H: raise ValueError('invalid collider '+o['id'])
                a,b,cw,ch=c; draw.rectangle((a,b,a+cw-1,b+ch-1),outline='#c66b35',width=2)
            q=o.get('interaction');
            if q is not None:
                if not ints(q,2) or not (0<=q[0]<W and gy<=q[1]<H): raise ValueError('invalid interaction '+o['id'])
                a,b=q; draw.ellipse((a-3,b-3,a+3,b+3),fill='#398d62')
        if o.get('role')=='player' and o.get('path'): blueprint.alpha_composite(Image.open(path.parent/o['path']).convert('RGBA'),tuple(o['xy']))
    for door in d.get('doors',[]):
        r=door['rect']; x,y,w,h=r
        if not ints(r,4) or w!=door['clear_width'] or min(w,h)<=0 or x<0 or y<0 or x+w>W or y+h>H: raise ValueError('invalid door')
        for draw in (pen,bd): draw.rectangle((x,y,x+w-1,y+h-1),outline='#398d62',width=2)
    for name,im in [('scene_preview',scene),('scene_grid',grid),('scale_layout',blueprint),('scene_overlay',overlay)]:
        im.save(out/(name+'.png')); im.resize((W*2,H*2),Image.Resampling.NEAREST).save(out/(name+'_2x.png'))
    screen=Image.new('RGBA',tuple(G['screen']),'#191715'); z=d['camera']['zoom']; scaled=scene.resize((round(W*z),round(H*z)),Image.Resampling.NEAREST); screen.alpha_composite(scaled,((G['screen'][0]-scaled.width)//2,(G['screen'][1]-scaled.height)//2)); screen.save(out/'game_preview.png')
    report={'layout_path':str(path.resolve()),'layout_sha256':sha(path),'geometry_render':'PASS','dimension_status':'FAIL' if failures else ('NOT TESTED' if missing else 'PASS'),'dimension_failures':failures,'missing_assets':missing,'placements':records,'art_review':'NOT TESTED','engine_review':'NOT TESTED','delivery':'BLOCKED','note':'Technical shared coordinates only. Static camera centered; demo camera/physics, design match, furniture surface heights and human approval require separate checks.'}
    (out/'scene_lock_report.json').write_text(json.dumps(report,indent=2),encoding='utf-8'); return report
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('layout');p.add_argument('output_dir'); a=p.parse_args(); r=render(a.layout,a.output_dir);print(json.dumps(r,indent=2));raise SystemExit(2 if r['dimension_failures'] or r['missing_assets'] else 0)
