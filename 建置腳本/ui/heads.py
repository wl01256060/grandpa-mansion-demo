# 遊戲 UI 底列的頭像：從角色參考圖（含背景的立繪）裁出臉部正方形，縮成 72×72
# 裁切框（原圖座標 x, y, 邊長）是看圖手動定的；爺爺用已核准的 grandpa.png 自動抓上半部
import sys; sys.dont_write_bytecode = True
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R/'grandpa-art/scripts')); import asset as A
OUT = R/'建置腳本/ui/heads'; OUT.mkdir(exist_ok=True)
BOX = {'qiqi': (170, 80, 220), 'jiahao': (170, 20, 220), 'meiling': (80, 20, 230), 'guanyu': (85, 0, 220), 'anran': (25, 10, 210)}
def shrink(G, x0, y0, s, size=72):
    h, w = len(G), len(G[0]); out = []
    for j in range(size):
        row = []
        for i in range(size):
            acc = [0, 0, 0, 0]; n = 0
            for yy in range(y0+j*s//size, y0+(j+1)*s//size):
                for xx in range(x0+i*s//size, x0+(i+1)*s//size):
                    n += 1
                    if 0 <= yy < h and 0 <= xx < w and G[yy][xx]:
                        p = G[yy][xx]; a = p[3] if len(p) == 4 else 255
                        for c in range(3): acc[c] += p[c]*a
                        acc[3] += a
            row.append((acc[0]//acc[3], acc[1]//acc[3], acc[2]//acc[3], acc[3]//max(n, 1)) if acc[3] else None)
        out.append(row)
    return out
for k, (x, y, s) in BOX.items():
    A.save(str(OUT/f'{k}.png'), shrink(A.load(str(R/f'grandpa-art/references/characters/{k}.png')), x, y, s), 1); print(k)
G = A.load(str(R/'grandpa-art/approved/grandpa.png')); h, w = len(G), len(G[0])
op = lambda p: p and (len(p) == 3 or p[3] > 20)
pts = [(x, y) for y in range(h) for x in range(w) if op(G[y][x])]
x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts); y0 = min(p[1] for p in pts); s = int((x1-x0)*.8)
A.save(str(OUT/'grandpa.png'), shrink(G, (x0+x1)//2-s//2, y0-2, s), 1); print('grandpa')
