#!/usr/bin/env python3
"""房間擺放檢查：搜索點有沒有卡在家具裡、走不走得到、要走多久，家具有沒有排成一排。
  layout.py check <配置.json> [--sprites <成品資料夾>] [--png <輸出圖.png>]
配置.json：
  {"room": [寬, 深], "start": [x, y],
   "furniture": [["id", 中心x, 腳底y, "種類"], ...],
   "spots": [["名稱", x, y], ...]}
座標都是房間座標（左上角是後牆左端的地板）。佔地用 spec.json 的 footprint，寬度不超過圖寬（和 demo 相同）。
主角腳底碰撞框 48x30、走路 282 px/s，和 demo 相同。
結束碼：0=PASS 1=REVIEW 2=FAIL"""
import argparse, json, statistics, sys
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = json.loads((ROOT/'references/spec.json').read_text(encoding='utf-8'))
PW, PH, SPEED, STEP = 48, 30, 282, 8
sys.path.insert(0, str(ROOT/'scripts'))

def check(a):
    L = json.loads(Path(a.layout).read_text(encoding='utf-8')); W, D = L['room']
    solids, fail, review = [], [], []
    for fid, cx, feet, t in L['furniture']:
        spec = SPEC['types'].get(t) or sys.exit(f'FAIL 沒有這個種類：{t}')
        fp = spec.get('footprint')
        if not fp: continue
        w = spec.get('w', fp[0])
        if a.sprites and (Path(a.sprites)/f'{fid}.png').exists():
            import asset; w = len(asset.load(Path(a.sprites)/f'{fid}.png')[0])
        fw, fh = min(fp[0], w), fp[1]; solids.append((fid, cx-fw//2, feet-fh, fw, fh))
    hit = lambda x, y, r: r[1] <= x < r[1]+r[3] and r[2] <= y < r[2]+r[4]
    def fits(x, y):
        l, t = x-PW//2, y-PH//2
        if l < 0 or t < 0 or l+PW > W or t+PH > D: return False
        return not any(l < r[1]+r[3] and l+PW > r[1] and t < r[2]+r[4] and t+PH > r[2] for r in solids)
    sx, sy = (round(v/STEP)*STEP for v in L['start'])
    if not fits(sx, sy): fail.append(f'出生點 {L["start"]} 卡在家具或牆裡')
    dist = {(sx, sy): 0}; q = deque([(sx, sy)])
    while q and fits(sx, sy):
        x, y = q.popleft()
        for dx, dy in ((STEP, 0), (-STEP, 0), (0, STEP), (0, -STEP)):
            n = (x+dx, y+dy)
            if n not in dist and fits(*n): dist[n] = dist[(x, y)]+STEP; q.append(n)
    times = []
    for name, x, y in L['spots']:
        inside = [r[0] for r in solids if hit(x, y, r)]
        if inside: fail.append(f'搜索點「{name}」在 {inside[0]} 的佔地裡'); continue
        near = [d for (px, py), d in dist.items() if (px-x)**2+(py-y)**2 <= 20**2]
        if not near: fail.append(f'搜索點「{name}」走不到'); continue
        times.append((min(near)/SPEED, name))
    # 排成一排：不靠後牆、左右牆、前牆的落地家具，有 3 件以上腳底高度幾乎相同
    side = {r[0] for r in solids if r[1] < a.wall or r[1]+r[3] > W-a.wall or r[2]+r[4] > D-a.wall//2}   # 靠左右牆、前牆的
    mid = sorted((feet, fid) for fid, cx, feet, t in L['furniture'] if feet > a.back and fid not in side)
    i = 0
    while i < len(mid):
        j = i
        while j+1 < len(mid) and mid[j+1][0]-mid[i][0] <= 8: j += 1
        if j-i >= 2: review.append('排成一排（腳底 y≈%d）：%s，請前後錯開' % (mid[i][0], '、'.join(f for _, f in mid[i:j+1])))
        i = j+1
    if times:
        med = statistics.median(t for t, _ in times); far = max(times)
        print(f'走到搜索點：中位數 {med:.1f} 秒，最遠「{far[1]}」{far[0]:.1f} 秒')
    if a.png: draw(a.png, W, D, solids, dist, L)
    for m in fail: print('FAIL', m)
    for m in review: print('REVIEW', m)
    if not fail and not review: print('PASS 搜索點都走得到，沒有卡在家具裡，也沒有排成一排')
    return 2 if fail else 1 if review else 0

def draw(out, W, D, solids, dist, L):
    import asset
    G = [[(70, 62, 56)]*W for _ in range(D)]
    for (x, y) in dist:
        for yy in range(max(0, y-STEP//2), min(D, y+STEP//2)):
            for xx in range(max(0, x-STEP//2), min(W, x+STEP//2)): G[yy][xx] = (150, 170, 140)
    for _, l, t, w, h in solids:
        for yy in range(max(0, t), min(D, t+h)):
            for xx in range(max(0, l), min(W, l+w)): G[yy][xx] = (140, 90, 60)
    for _, x, y in L['spots']:
        for yy in range(max(0, y-5), min(D, y+6)):
            for xx in range(max(0, x-5), min(W, x+6)): G[yy][xx] = (240, 200, 60)
    asset.save(out, G); print('配置圖：', out, '（綠＝走得到、褐＝家具佔地、黃＝搜索點）')

P = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); S = P.add_subparsers(dest='cmd', required=True)
q = S.add_parser('check'); q.add_argument('layout'); q.add_argument('--sprites'); q.add_argument('--png'); q.add_argument('--back', type=int, default=90, help='腳底 y 小於這個值算靠後牆，不檢查排成一排'); q.add_argument('--wall', type=int, default=60, help='佔地離左右牆不到這個距離算靠牆')
a = P.parse_args(); sys.exit(check(a))
