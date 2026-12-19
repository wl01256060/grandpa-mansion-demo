# 把搜索後的原圖規格化：寬度對齊原本家具的寬度（上面多了浮起的物品，所以不能照高度縮）
# 用法：/usr/bin/python3 -B 建置腳本/search/norm.py [id-s ...]
import json, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R/'grandpa-art/scripts')); sys.dont_write_bytecode = True
import asset as A
SH = {'lv2-gifts':'round','lv2-massage':'round','kt2-baskets':'round','kt2-intercom':'none','kt2-bin':'round','kt2-crocks':'round','kt2-watertable':'round','lv2-armchair':'round','lv2-sidetable':'round'}
ids = sys.argv[1:] or sorted(p.stem for p in (R/'家具生成/原圖').glob('*-s.png') if p.stem[:4] in ('lv2-','kt2-'))
for sid in ids:
    src = sid[:-2]; j = json.loads((R/f'家具生成/成品/{src}.json').read_text(encoding='utf-8'))
    __import__('os').environ['ASSET_ALLOW_PARTS']='1'
    try: S = A.isolate(A.cutout(A.load(str(R/f'家具生成/原圖/{sid}.png')))); sh, sw = len(S), len(S[0])
    except SystemExit as e: print(sid, e); continue
    w = j['body'][0]; t = j['type']+'_s'
    p = R/'grandpa-art/references/spec.json'; d = json.loads(p.read_text(encoding='utf-8'))
    d['types'][t] = {'w': w, 'h': round(w*sh/sw), 'footprint': j['footprint']}
    p.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding='utf-8')
    r = subprocess.run(['/usr/bin/python3','-B',str(R/'grandpa-art/scripts/asset.py'),'sprite',str(R/f'家具生成/原圖/{sid}.png'),sid,'--type',t,'--shadow',SH.get(src,'box'),'--out',str(R/'家具生成/成品')],capture_output=True,text=True,env={**__import__('os').environ,'ASSET_ALLOW_PARTS':'1'})
    print(sid, (r.stdout+r.stderr).strip().splitlines()[-1][:90])
