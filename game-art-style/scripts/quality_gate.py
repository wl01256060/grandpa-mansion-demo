import json, sys, hashlib
from pathlib import Path

def main():
    if len(sys.argv)!=5: raise SystemExit('usage: quality_gate.py furniture_report scene_report review output')
    f,s,r=[json.loads(Path(p).read_text()) for p in sys.argv[1:4]]
    root=Path(sys.argv[3]).resolve().parent
    def digest(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
    def valid(e):
        if not isinstance(e,dict) or not e.get('path') or not e.get('sha256'): return False
        p=root/e['path']; return p.is_file() and digest(p)==e['sha256']
    files=r.get('delivery_files',[])
    bundle=hashlib.sha256(json.dumps(sorted([(e.get('path',''),e.get('sha256','')) for e in files]),ensure_ascii=False).encode()).hexdigest()
    tasks={}
    def add(key,reason): tasks.setdefault(key,[]).append(reason)
    if not files or not all(valid(e) for e in files): add('scene:bundle','missing or changed delivery files')
    if r.get('bundle_sha256')!=bundle: add('scene:bundle','review bundle hash mismatch')
    required=[(s.get('layout_path'),s.get('layout_sha256'))]+[(x.get('path'),x.get('sha256')) for x in s.get('placements',[])]
    required += [(str(Path(x).resolve()),digest(x)) for x in sys.argv[1:3]]
    covered={(str((root/e['path']).resolve()),e['sha256']) for e in files if valid(e)}
    if any(not p or (str(Path(p).resolve()),h) not in covered for p,h in required): add('scene:bundle','layout, actual sprites and reports must be covered')
    for name in ('scene_preview.png','scene_grid.png','scale_layout.png','scene_overlay.png','demo.html'):
        if not any(Path(e.get('path','')).name==name and valid(e) for e in files): add('scene:bundle','missing '+name)
    if f.get('mode')!='VERIFY': add('scene:furniture','explicit VERIFY report required')
    if f.get('player_status')!='PASS': add('player','verify native player height')
    for a in f.get('assets',[]):
        if a.get('dimension')!='PASS': add(a['id'],f"repair dimensions {a.get('visible')} -> {a.get('target')}; regenerate without stretching")
        if a.get('surface_status') not in ('PASS','N/A'): add(a['id'],'measure or repair interaction surface')
        if a.get('status')!='PASS' and a['id'] not in tasks: add(a['id'],'review furniture status')
    for k in s.get('dimension_failures',[]):
        if k not in tasks: add(k,'repair native dimensions')
    for k in s.get('missing_assets',[]): add(str(k),'produce missing asset')
    if s.get('geometry_render')!='PASS': add('scene:geometry','repair shared layout/render')
    if s.get('dimension_status')!='PASS' and not s.get('dimension_failures'): add('scene:dimensions','verify scene dimension report')
    if f.get('production_gate')!='PASS' and not tasks: add('scene:furniture','resolve furniture gate')
    if not f.get('assets'): add('scene:furniture','missing furniture measurements')
    if r.get('layout_sha256')!=s.get('layout_sha256') or not s.get('layout_sha256'): add('scene:review','review must match current layout hash')
    checks=['alpha','pixel_style','tiles','architecture_join','atlas','asset_completeness','overlay','collision','interaction','camera','speed','timer']
    for k in checks:
        a=r.get('technical',{}).get(k,{})
        if a.get('status')!='PASS' or not valid(a.get('evidence')): add('scene:'+k,'verify mandatory check with evidence')
    scores={}
    for k in ('interior','style','material_light'):
        a=r.get('visual',{}).get(k,[])
        ok=len(a)==5 and all(type(x.get('score')) is int and 0<=x['score']<=20 and valid(x.get('evidence')) and x.get('status')=='PASS' and x.get('reason') for x in a)
        scores[k]=sum(x['score'] for x in a) if ok else None
        if not ok: add('scene:'+k,'inspect and repair visual quality with five evidenced scores')
    attempts=r.get('attempts',{})
    plan=[{'id':k,'reasons':v,'attempts':len(attempts.get(k,[])),'action':'BLOCKED_LIMIT' if len(attempts.get(k,[]))>=3 or (k.startswith('scene:') and r.get('scene_rounds',0)>=3) else 'REPAIR_OR_VERIFY'} for k,v in tasks.items()]
    approved=r.get('user_approval',{}); status='BLOCKED' if plan else ('APPROVED' if approved.get('approved') is True and valid(approved.get('evidence')) and approved.get('bundle_sha256')==bundle and approved.get('layout_sha256')==s.get('layout_sha256') else 'READY_FOR_REVIEW')
    Path(sys.argv[4]).write_text(json.dumps({'status':status,'scores':scores,'bundle_sha256':bundle,'tasks':plan,'layout_sha256':s.get('layout_sha256')},indent=2,ensure_ascii=False))
    print(status, len(plan),'tasks'); return 2 if plan else 0
if __name__=='__main__': sys.exit(main())
