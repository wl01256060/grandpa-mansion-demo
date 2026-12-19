# 拿掉搜索後圖片裡浮起的物品和閃光：只留最大的一塊（家具本體＋陰影），再切掉上方空白
# 用法：/usr/bin/python3 -B 建置腳本/search/strip.py <id-s> ...（直接改 家具生成/成品/<id-s>.png）
import sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R/'grandpa-art/scripts')); sys.dont_write_bytecode = True
import asset as A
for sid in sys.argv[1:]:
    f = R/f'家具生成/成品/{sid}.png'; G = A.load(str(f)); h, w = len(G), len(G[0])
    on = lambda x, y: G[y][x] and (len(G[y][x]) == 3 or G[y][x][3] > 0)
    lab = [[0]*w for _ in range(h)]; comps = []
    for y in range(h):
        for x in range(w):
            if on(x, y) and not lab[y][x]:
                n = len(comps)+1; st = [(x, y)]; lab[y][x] = n; pts = []
                while st:
                    cx, cy = st.pop(); pts.append((cx, cy))
                    for dx in (-1, 0, 1):
                        for dy in (-1, 0, 1):
                            nx, ny = cx+dx, cy+dy
                            if 0 <= nx < w and 0 <= ny < h and not lab[ny][nx] and on(nx, ny): lab[ny][nx] = n; st.append((nx, ny))
                comps.append(pts)
    keep = max(range(len(comps)), key=lambda i: len(comps[i]))+1
    top = min(y for x, y in comps[keep-1])
    out = [[(G[y][x] if lab[y][x] == keep else (0, 0, 0, 0)) for x in range(w)] for y in range(top, h)]
    A.save(str(f), out, 1); print(sid, f'{len(comps)-1} 塊拿掉，高 {h}→{len(out)}')
