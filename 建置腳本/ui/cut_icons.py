# 把 ChatGPT 生的圖示表（洋紅底、整齊格子）切成單張圖 
#   UI 圖示：原圖/ui-icons.png（5×4）→ icons/<名稱>.png，最長邊 64px（遊戲裡畫成 20～60px）
#   道具圖：原圖/items-living.png、items-kitchen.png（各 5×2，2026-12-19 使用者要求「每個尺寸一樣」）
#           → items/<道具名>.png，一律 64×64 的像素格（最長邊 60、置中、2px 外框，照家具風格）
# 每格去背、去掉零碎殘點和鄰格跨過來的碎片、裁到內容再縮圖
import sys; sys.dont_write_bytecode = True
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R/'grandpa-art/scripts')); import asset as A
op = lambda p: p is not None and (len(p) == 3 or p[3] > 0)
def pixel(G, ax, ay, bx, by, n=64, fit=60, k=1, line=2):
    """道具圖用：縮成 n×n 的像素格（每格取最多的顏色、不平均，保留硬邊），邊緣 line 圈改成外框色，再放大 k 倍（最近鄰）。
    2026-12-19 使用者：先嫌像素感太少（平滑縮圖）→ 32 格放大 3 倍又「太像素」→ 照家具風格：
    64 格、1 格 = 遊戲 1px、2px 外框，外框色和家具一樣 (23,18,20)。遊戲裡 1:1 畫。"""
    from collections import Counter
    s = max(bx-ax, by-ay)/fit; ow, oh = max(1, round((bx-ax)/s)), max(1, round((by-ay)/s))
    ox, oy = (n-ow)//2, (n-oh)//2; P = [[None]*n for _ in range(n)]
    for j in range(oh):
        for i in range(ow):
            cs = []; tot = 0
            for yy in range(ay+int(j*s), min(by, ay+int((j+1)*s))):
                for xx in range(ax+int(i*s), min(bx, ax+int((i+1)*s))):
                    tot += 1; q = G[yy][xx]
                    if op(q) and (len(q) == 3 or q[3] > 128): cs.append(q[:3])
            if tot and len(cs) > tot*.45:
                m = Counter((c[0]>>4, c[1]>>4, c[2]>>4) for c in cs).most_common(1)[0][0]
                pick = [c for c in cs if (c[0]>>4, c[1]>>4, c[2]>>4) == m]
                P[oy+j][ox+i] = tuple(sum(c[t] for c in pick)//len(pick) for t in range(3))+(255,)
    O = [r[:] for r in P]; edge = P
    for _ in range(line):   # 一圈一圈往內描邊
        nxt = [r[:] for r in edge]
        for y in range(n):
            for x in range(n):
                if edge[y][x] and edge[y][x] != 'E' and any(not (0 <= x+dx < n and 0 <= y+dy < n) or edge[y+dy][x+dx] in (None, 'E') for dx, dy in ((1,0),(-1,0),(0,1),(0,-1))):
                    O[y][x] = (23, 18, 20, 255); nxt[y][x] = 'E'
        edge = nxt
    return [[O[y//k][x//k] for x in range(n*k)] for y in range(n*k)]
def cut(src, NAMES, OUT, size=64, square=0, px=False):
    OUT.mkdir(exist_ok=True)
    G = A.cutout(A.load(str(src))); h, w = len(G), len(G[0]); nr, nc = len(NAMES), len(NAMES[0])
    for r, row in enumerate(NAMES):
        for c, name in enumerate(row):
            x0, x1, y0, y1 = c*w//nc, (c+1)*w//nc, r*h//nr, (r+1)*h//nr
            pts = {(x, y) for y in range(y0, y1) for x in range(x0, x1) if op(G[y][x])}
            # 去掉零碎的去背殘點：只留大於最大塊 3% 的連通塊（星星光芒、訊號格這種多塊的圖示會保留）
            comps, seen = [], set()
            for q in pts:
                if q in seen: continue
                st, c = [q], []; seen.add(q)
                while st:
                    x, y = st.pop(); c.append((x, y))
                    for d in ((1,0),(-1,0),(0,1),(0,-1)):
                        n = (x+d[0], y+d[1])
                        if n in pts and n not in seen: seen.add(n); st.append(n)
                comps.append(c)
            big = max(map(len, comps))
            edge = lambda c: any(x in (x0, x1-1) or y in (y0, y1-1) for x, y in c)   # 鄰格圖示跨過來的碎片
            keep = {q for c in comps if len(c) > .03*big and (len(c) == big or not edge(c)) for q in c}
            for q in pts - keep: G[q[1]][q[0]] = None
            pts = keep
            ax, bx = min(p[0] for p in pts), max(p[0] for p in pts)+1; ay, by = min(p[1] for p in pts), max(p[1] for p in pts)+1
            if px: A.save(str(OUT/f'{name}.png'), pixel(G, ax, ay, bx, by), 1); print(name, 'pixel 64'); continue
            s = max(bx-ax, by-ay)/size; ow, oh = max(1, round((bx-ax)/s)), max(1, round((by-ay)/s)); out = []
            for j in range(oh):
                line = []
                for i in range(ow):
                    acc = [0, 0, 0, 0]; n = 0
                    for yy in range(ay+int(j*s), max(ay+int(j*s)+1, ay+int((j+1)*s))):
                        for xx in range(ax+int(i*s), max(ax+int(i*s)+1, ax+int((i+1)*s))):
                            n += 1; p = G[yy][xx] if yy < by and xx < bx else None
                            if op(p):
                                a = p[3] if len(p) == 4 else 255
                                for k in range(3): acc[k] += p[k]*a
                                acc[3] += a
                    line.append((acc[0]//acc[3], acc[1]//acc[3], acc[2]//acc[3], min(255, acc[3]//n*1)) if acc[3] else None)
                out.append(line)
            if square:   # 放進 square×square 的透明畫布正中間
                pad = [[None]*square for _ in range(square)]; ox, oy = (square-ow)//2, (square-oh)//2
                for j, line in enumerate(out): pad[oy+j][ox:ox+ow] = line
                out = pad
            A.save(str(OUT/f'{name}.png'), out, 1); print(name, bx-ax, by-ay, '->', ow, oh)
U = R/'建置腳本/ui'
cut(U/'原圖/ui-icons.png', [['calendar', 'stopwatch', 'crown', 'heart', 'magnifier'], ['gift', 'hand', 'key', 'signal', '1p'],
    ['mood0', 'mood1', 'mood2', 'mood3', 'mood4'], ['rank1', 'rank2', 'rank3', 'rank4', 'sparkle']], U/'icons')
cut(U/'原圖/items-living.png', [['麻油雞', '偷喝雞湯的照片', '遺囑範本', '暖暖包', '威而鋼'], ['黑膠唱片', '舊皮夾', '黏在椅子上的膠', '老花眼鏡', '灌了鉛的骰子']], U/'items', 88, 96, px=True)
cut(U/'原圖/items-kitchen.png', [['加了瀉藥的湯', '空紅包', '鮮魚湯', '偷改的願望清單', '對講機'], ['鮑魚罐頭', '米缸現金', '陳年普洱茶', '過期營養品', '茶具組']], U/'items', 88, 96, px=True)
