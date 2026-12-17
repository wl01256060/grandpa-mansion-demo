# 把 AI 生的走路分格表（2 列 × 5 格）切成 10 格，用同一個縮放比例規格化（保留身體上下起伏），腳底對齊。
# 用法：/usr/bin/python3 -I 建置腳本/hero/cut_sheet.py <分格表原圖> <角色id> <輸出前綴，例如 角色測試/成品/qq-right-k> [身高，預設 150]
# 輸出 <前綴>0.png … <前綴>9.png（192×192 畫布，腳底在 y=176、水平以頭頂中心對齊 x=96）
import sys
sys.dont_write_bytecode = True
args = sys.argv[1:]; sys.argv = ['x']
sys.path.insert(0, __import__('os').path.abspath(__file__).split('/建置腳本/')[0]+'/'+'grandpa-art/scripts')
import asset as A
src, who, pre = args[0], args[1], args[2]; TALL = int(args[3]) if len(args) > 3 else 150
ch = A.SPEC['characters'][who]
A.restrict('character', ch.get('exclude', []), [])
M = A.cutout(A.load(src)); H, W = len(M), len(M[0])
def bands(flags, gap):
    out, s = [], None
    for i, f in enumerate(flags + [False]*gap):
        if f and s is None: s, e = i, i
        if f: e = i
        if s is not None and not f and i-e >= gap: out.append((s, e)); s = None
    return out
rowsb = [b for b in bands([any(M[y]) for y in range(H)], 12) if b[1]-b[0] > H/6]
if len(rowsb) != 2: raise SystemExit('FAIL 找不到 2 列，找到 %d 列' % len(rowsb))
cells = []
for y0, y1 in rowsb:
    colsb = [b for b in bands([any(M[y][x] for y in range(y0, y1+1)) for x in range(W)], 12) if b[1]-b[0] > W/30]
    if len(colsb) != 5: raise SystemExit('FAIL 一列找到 %d 格，應為 5' % len(colsb))
    for x0, x1 in colsb:
        P = 4; sub = [r[x0:x1+1] for r in M[y0:y1+1]]; ww = len(sub[0])+2*P
        cells.append(A.isolate([[None]*ww for _ in range(P)]+[[None]*P+r+[None]*P for r in sub]+[[None]*ww for _ in range(P)]))
k = TALL/max(len(c) for c in cells)
G0 = []
for c in cells:
    G, err = A.resample(c, max(1, round(len(c[0])*k)), max(1, round(len(c)*k)), A.SPEC['line_weight'])
    G0.append(A.outline(A.despeckle(G), A.SPEC['outline_px']))
for i, G in enumerate(G0):
    h, w = len(G), len(G[0])
    crown = [x for y in range(min(20, h)) for x in range(w) if G[y][x]]; cx = round(sum(crown)/len(crown))
    C = [[None]*192 for _ in range(192)]
    for y in range(h):
        for x in range(w):
            if G[y][x] and 0 <= 96-cx+x < 192: C[176-h+y][96-cx+x] = G[y][x]
    A.save('%s%d.png' % (pre, i), C, 1)
print('OK 10 格，縮放 %.4f，高度' % k, [len(G) for G in G0])
