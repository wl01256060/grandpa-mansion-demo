# 搜索後的圖只換「打開的那一塊」：其餘照用原本的家具圖，搜索前後家具才不會像在移動。
# 1) 把重生的 <id>-s 對齊原圖（找最吻合的位移）；2) 只把 BOX 範圍（原圖座標，可超出原圖）貼到原圖上
# 用法：/usr/bin/python3 -B 建置腳本/search/patch.py [--sheet out.png] [id ...]
#   讀 家具生成/成品/<id>-s.png（norm.py＋strip.py 的結果），寫 家具生成/成品/<id>-open.png
import sys, json
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R/'grandpa-art/scripts')); sys.dont_write_bytecode = True
import asset as A
BOX = json.loads((Path(__file__).parent/'boxes.json').read_text(encoding='utf-8')) if (Path(__file__).parent/'boxes.json').exists() else {}
D = R/'家具生成/成品'
def px(G, x, y):
    if 0 <= y < len(G) and 0 <= x < len(G[0]):
        p = G[y][x]
        if p and (len(p) == 3 or p[3] > 0): return tuple(p[:3])
    return None
def align(O, S):
    # 底部對齊為起點，在 ±8px 內找最吻合的位移（只比對兩邊都有顏色的像素）
    oh, ow, sh, sw = len(O), len(O[0]), len(S), len(S[0]); best = None
    for dy in range(oh-sh-8, oh-sh+9):
        for dx in range((ow-sw)//2-8, (ow-sw)//2+9):
            e = n = 0
            for y in range(0, oh, 2):
                for x in range(0, ow, 2):
                    a = px(O, x, y); b = px(S, x-dx, y-dy)
                    if a and b: e += sum(abs(i-j) for i, j in zip(a, b)); n += 1
                    elif a or b: e += 200; n += 1
            if n and (best is None or e/n < best[0]): best = (e/n, dx, dy)
    return best[1], best[2]
def build(k):
    O = A.load(str(D/f'{k}.png')); S = A.load(str(D/f'{k}-s.png')); dx, dy = align(O, S)
    bs = BOX[k] if isinstance(BOX[k][0], list) else [BOX[k]]   # 原圖座標；可為負或超出原圖，代表打開後伸出去的部分；可給多塊
    L, T = min(0, *[b[0] for b in bs]), min(0, *[b[1] for b in bs]); W = max(len(O[0]), *[b[2] for b in bs])-L; H = max(len(O), *[b[3] for b in bs])-T
    C = [[(0, 0, 0, 0)]*W for _ in range(H)]
    for y in range(len(O)):
        for x in range(len(O[0])): C[y-T][x-L] = O[y][x] if O[y][x] else (0, 0, 0, 0)
    for x0, y0, x1, y1 in bs:
        for y in range(y0, y1):
            for x in range(x0, x1):
                sy, sx = y-dy, x-dx
                p = S[sy][sx] if 0 <= sy < len(S) and 0 <= sx < len(S[0]) else None
                C[y-T][x-L] = p if p else (0, 0, 0, 0)
    A.save(str(D/f'{k}-open.png'), C, 1)
    (D/f'{k}-open.json').write_text(json.dumps({'from': k, 'offset': [L, T], 'align': [dx, dy], 'box': BOX[k]}), encoding='utf-8')
    print(k, 'align', dx, dy, 'offset', L, T, 'size', W, H)
def sheet(ks, out):
    rows = []
    for k in ks:
        O = A.load(str(D/f'{k}.png')); S = A.load(str(D/f'{k}-s.png')); dx, dy = align(O, S); h, w = len(O), len(O[0])
        Dm = [[None]*w for _ in range(h)]
        for y in range(h):
            for x in range(w):
                a = px(O, x, y); b = px(S, x-dx, y-dy); d = (sum(abs(i-j) for i, j in zip(a, b)) if a and b else (255 if (a or b) else 0))
                Dm[y][x] = (min(255, d), 0, 0, 255) if d > 90 else ((a or (40, 40, 40))+(255,))
        for y in range(0, h, 10):
            for x in range(w): Dm[y][x] = (0, 160, 255, 255) if y % 50 == 0 else Dm[y][x]
        for x in range(0, w, 10):
            for y in range(h): Dm[y][x] = (0, 160, 255, 255) if x % 50 == 0 else Dm[y][x]
        rows.append(Dm); print(k, 'size', w, h, 'align', dx, dy)
    W = max(len(r[0]) for r in rows)+20; H = sum(len(r)+20 for r in rows)
    C = [[(230, 225, 215, 255)]*W for _ in range(H)]; y0 = 10
    for r in rows:
        for y, row in enumerate(r):
            for x, p in enumerate(row): C[y0+y][10+x] = p
        y0 += len(r)+20
    A.save(out, C, 2)
a = sys.argv[1:]
if a[:1] == ['--sheet']: sheet(a[2:], a[1])
else:
    for k in a or BOX: build(k)
