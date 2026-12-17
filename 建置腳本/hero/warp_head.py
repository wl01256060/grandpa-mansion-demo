# 長髮角色的頭身比校正：在高解析度原圖上把頭放大到 2.2 頭身，下巴以下的寬度在一段距離內慢慢回到原本比例（不會在肩膀出現一條橫線）。
# 用法：/usr/bin/python3 -I 建置腳本/hero/warp_head.py <原圖> <輸出> <下巴 y（以去背後人物頂端為 0）> [過渡長度比例，預設 0.25]
# 之後用 asset.py sprite 正常規格化（不要加 --neck）。
import sys
sys.dont_write_bytecode = True
sys.argv, args = ['x'], sys.argv[1:]
sys.path.insert(0, __import__('os').path.abspath(__file__).split('/建置腳本/')[0]+'/'+'grandpa-art/scripts')
import asset as A
src, out, chin = args[0], args[1], int(args[2]); band_k = float(args[3]) if len(args) > 3 else .25
HEAD, BODY = 66, 84                      # 目標：頭 66、全身 150
R = A.load(src); H, W = len(R), len(R[0])
S = A.isolate(A.cutout(R))               # 用去背結果找人物範圍
op = lambda p: p is not None
ys = [y for y in range(len(S)) if any(op(p) for p in S[y])]
# isolate 會裁到人物外框；用原圖找人物在原圖中的位置（比對去背前後大小）
bg = R[0][0]
def fg(p): return sum(abs(p[i]-bg[i]) for i in range(3)) > 60
rows = [y for y in range(H) if any(fg(R[y][x]) for x in range(0, W, 2))]
T, Bt = rows[0], rows[-1]
cols = [x for x in range(W) if any(fg(R[y][x]) for y in range(T, Bt, 2))]
cx = (cols[0]+cols[-1])/2
Cy = T + chin
hh, hb = Cy-T, Bt-Cy
f = HEAD/BODY*hb/hh
band = band_k*hb
print('頭 %d 身 %d → 頭放大 %.2f 倍，過渡 %d px' % (hh, hb, f, band))
if f < 1: raise SystemExit('頭已經夠大，不用校正')
nh, nw = round(H + hh*(f-1)), round(W*f)
ncx = cx*f
out_img = []
for y2 in range(nh):
    if y2 < T + hh*f:
        y = T + (y2-T)/f if y2 >= T else y2
        s = f
    else:
        d = y2 - (T + hh*f); y = Cy + d
        t = min(1, d/band); t = t*t*(3-2*t)      # 平滑過渡
        s = f + (1-f)*t
    y = min(H-1, max(0, int(y)))
    row = R[y]
    out_img.append([row[min(W-1, max(0, int(cx + (x2-ncx)/s)))] if 0 <= cx + (x2-ncx)/s < W else bg for x2 in range(nw)])
A.save(out, out_img, 1)
print('OK', out, nw, nh)
