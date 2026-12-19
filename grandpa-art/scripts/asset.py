#!/usr/bin/env python3
"""《爺爺還沒死》素材規格化。不需安裝套件（有 Pillow 會用它讀檔）。
  asset.py prompt <種類> "<英文外觀描述>"   或   asset.py prompt <角色id>
  asset.py sprite <原圖> <id> --type <種類> --out <資料夾>
  asset.py wall   <原圖> <id> --out <資料夾> [--bands 飾條底 護牆板頂 踢腳頂]   (原圖 y 座標)
                  [--plain [色碼]]   素牆：抹平壁紙雲紋，可指定色票內的牆色
                  [--paper 花紋圖 [--solo]]   花紋牆：用素牆原圖的飾條＋另一張雙色花紋圖
  asset.py floor  <原圖> <id> --out <資料夾> [--parquet]   (4x4 格拼花原圖，不鏡射)
  asset.py seam   <磁磚.png> [--wall]   (接縫檢查，並輸出拼好的預覽圖)
                 （prompt 可加 --room living、--side 側向家具、--view right|back 角色轉向）
                 （sprite 可加 --side：檢查側向家具有沒有透視）
  asset.py match  <正面.png> <其他方向.png> [--fix 輸出.png]   檢查衣服顏色是否和正面一致
  asset.py mirror <朝右.png> <朝左.png>
  asset.py lineup <輸出.png> <素材.png>...
結束碼：0=PASS 1=REVIEW(看警告) 2=FAIL(要重生)"""
import argparse, collections, json, struct, sys, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = json.loads((ROOT / 'references/spec.json').read_text(encoding='utf-8'))
def colors(skip=()):
    return [tuple(int(h[i:i+2], 16) for i in (0, 2, 4)) for k, ramp in SPEC['palette'].items() if k not in skip for h in ramp]
PALETTE = colors()

# ---------- PNG ----------
def load(path):
    try:
        from PIL import Image
    except ImportError:
        return load_plain(path)
    im = Image.open(path).convert('RGBA')
    w, h = im.size
    d = im.tobytes()
    return [[tuple(d[(y*w+x)*4:(y*w+x)*4+4]) for x in range(w)] for y in range(h)]

def load_plain(path):
    d = Path(path).read_bytes()
    if d[:8] != b'\x89PNG\r\n\x1a\n':
        raise SystemExit('FAIL 不是 PNG，請先轉存成 PNG')
    p, idat = 8, b''
    while p < len(d):
        n = struct.unpack('>I', d[p:p+4])[0]; t = d[p+4:p+8]; b = d[p+8:p+8+n]; p += 12+n
        if t == b'IHDR': w, h, bd, ct, _, _, il = struct.unpack('>IIBBBBB', b)
        elif t == b'IDAT': idat += b
    if bd != 8 or il or ct not in (2, 6):
        raise SystemExit('FAIL 不支援的 PNG 格式，請安裝 Pillow')
    ch = 3 if ct == 2 else 4; st = w*ch; raw = zlib.decompress(idat); prev = bytearray(st); out = []; q = 0
    for _ in range(h):
        f = raw[q]; L = bytearray(raw[q+1:q+1+st]); q += 1+st
        for i in range(st):
            a = L[i-ch] if i >= ch else 0; u = prev[i]; c = prev[i-ch] if i >= ch else 0
            if f == 1: L[i] = (L[i]+a) & 255
            elif f == 2: L[i] = (L[i]+u) & 255
            elif f == 3: L[i] = (L[i]+((a+u) >> 1)) & 255
            elif f == 4:
                pa, pb, pc = abs(u-c), abs(a-c), abs(a+u-2*c)
                L[i] = (L[i]+(a if pa <= pb and pa <= pc else u if pb <= pc else c)) & 255
        prev = L
        out.append([tuple(L[i:i+4]) if ch == 4 else (L[i], L[i+1], L[i+2], 255) for i in range(0, st, ch)])
    return out

def blend(p, bg):
    if len(p) == 3: return p+(255,)
    if bg is None: return p
    a = p[3]/255; return tuple(round(p[i]*a+bg[i]*(1-a)) for i in range(3))+(255,)

def save(path, G, zoom=1, bg=None):
    """G: 每格為 RGB、RGBA 或 None(透明)"""
    none = b'\0\0\0\0' if bg is None else bytes(bg+(255,))
    rows = []
    for r in G:
        line = b'\0'+b''.join((bytes(blend(p, bg)) if p else none)*zoom for p in r)
        rows += [line]*zoom
    c = lambda t, b: struct.pack('>I', len(b))+t+b+struct.pack('>I', zlib.crc32(t+b))
    Path(path).write_bytes(b'\x89PNG\r\n\x1a\n'+c(b'IHDR', struct.pack('>IIBBBBB', len(G[0])*zoom, len(G)*zoom, 8, 6, 0, 0, 0))
                           + c(b'IDAT', zlib.compress(b''.join(rows), 9))+c(b'IEND', b''))

# ---------- 色票（OKLab 比對，避免膚色與灰色互串） ----------
def lab(c):
    r, g, b = [(v/255/12.92 if v <= 10 else ((v/255+.055)/1.055)**2.4) for v in c]
    l = (.4122214708*r+.5363325363*g+.0514459085*b)**(1/3)
    m = (.2119034982*r+.6806995451*g+.1073969566*b)**(1/3)
    s = (.0883024619*r+.2817188376*g+.6299787005*b)**(1/3)
    return (.2104542553*l+.793617785*m-.0040720468*s, 1.9779984951*l-2.428592205*m+.4505937099*s, .0259040371*l+.7827717662*m-.808675766*s)
PLAB = [lab(c) for c in PALETTE]
LABOF = dict(zip(PALETTE, PLAB))
OUTLINE = [tuple(int(h[i:i+2], 16) for i in (0, 2, 4)) for h in SPEC['palette']['outline']]
def dist(a, b): return (a[0]-b[0])**2+4*((a[1]-b[1])**2+(a[2]-b[2])**2)
_cache = {}
def restrict(kind, extra=(), allow=()):
    """依用途限制可用色系：家具不套膚色、牆地不套布料色"""
    global PALETTE, PLAB
    bad = set(extra)-set(SPEC['palette'])
    if bad: raise SystemExit('FAIL 沒有這個色系：'+' '.join(bad)+'。可用：'+' '.join(SPEC['palette']))
    PALETTE = colors([k for k in SPEC['palette_exclude'][kind] if k not in allow]+list(extra)); PLAB = [lab(c) for c in PALETTE]; _cache.clear()
def snap(c):
    k = (c[0] >> 2, c[1] >> 2, c[2] >> 2)
    if k not in _cache:
        q = lab(tuple(v*4+2 for v in k))
        i = min(range(len(PALETTE)), key=lambda i: dist(q, PLAB[i]))
        _cache[k] = (PALETTE[i], dist(q, PLAB[i])**.5)
    return _cache[k]

# ---------- 步驟 ----------
def magenta(p): return min(p[0], p[2])-p[1]
def green(p): return p[1]-max(p[0], p[2])

def cutout(R):
    h, w = len(R), len(R[0])
    if sum(p[3] < 128 for r in R for p in r) > .02*w*h:
        return [[p[:3] if p[3] >= 200 else None for p in r] for r in R]
    edge = R[0]+R[-1]+[r[0] for r in R]+[r[-1] for r in R]
    key = max((magenta, green), key=lambda f: sum(f(p) >= 70 for p in edge))     # 洋紅或純綠背景
    if sum(key(p) >= 70 for p in edge) < .9*len(edge):
        raise SystemExit('FAIL 背景不是純洋紅 #FF00FF 或純綠 #00FF00（或物件碰到邊緣），請重生')
    M = [[None if key(p) >= 70 else p[:3] for p in r] for r in R]
    for _ in range(3):      # 去掉混到洋紅的邊
        kill = [(x, y) for y in range(h) for x in range(w) if M[y][x] and key(M[y][x]) >= 22 and abs(M[y][x][0]-M[y][x][2]) < 70
                and any(0 <= x+i < w and 0 <= y+j < h and not M[y+j][x+i] for i, j in ((1,0),(-1,0),(0,1),(0,-1)))]
        for x, y in kill: M[y][x] = None
    return M

def isolate(M):
    h, w = len(M), len(M[0]); seen = [bytearray(w) for _ in range(h)]; comps = []
    for y in range(h):
        for x in range(w):
            if M[y][x] and not seen[y][x]:
                seen[y][x] = 1; st = [(x, y)]; c = []
                while st:
                    a, b = st.pop(); c.append((a, b))
                    for i in (a-1, a, a+1):
                        for j in (b-1, b, b+1):
                            if 0 <= i < w and 0 <= j < h and M[j][i] and not seen[j][i]: seen[j][i] = 1; st.append((i, j))
                comps.append(c)
    if not comps: raise SystemExit('FAIL 找不到物件')
    comps.sort(key=len, reverse=True)
    # 搜索後的圖（浮起的枕頭、毛毯、蓋子）本來就是分開的兩塊：設 ASSET_ALLOW_PARTS=1 時不擋
    if len(comps) > 1 and len(comps[1]) > .15*len(comps[0]) and not __import__('os').environ.get('ASSET_ALLOW_PARTS'): raise SystemExit('FAIL 圖裡不只一件物件，請重生單件')
    pts = [p for c in comps if len(c) > .005*len(comps[0]) for p in c]
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts); y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    if x0 < 2 or y0 < 2 or x1 > w-3 or y1 > h-3: raise SystemExit('FAIL 物件被畫面邊緣切到，請重生並留邊')
    out = [[None]*(x1-x0+1) for _ in range(y1-y0+1)]
    for x, y in pts: out[y-y0][x-x0] = M[y][x]
    return out

def resample(S, ow, oh, line=1):
    h, w = len(S), len(S[0]); G = []; err = n = 0
    for y in range(oh):
        ys = range(y*h//oh, max(y*h//oh+1, (y+1)*h//oh)); row = []
        for x in range(ow):
            votes = collections.Counter(); total = solid = 0
            for j in ys:
                for i in range(x*w//ow, max(x*w//ow+1, (x+1)*w//ow)):
                    total += 1
                    if S[j][i]:
                        solid += 1; c, e = snap(S[j][i]); votes[c] += line if c in OUTLINE else 1; err += e; n += 1
            row.append(votes.most_common(1)[0][0] if solid*2 >= total else None)
        G.append(row)
    return G, err/max(1, n)

def soft(S, ow, oh):
    """家具用：每格取平均色，保留柔和明暗（不套色票，套了會變成硬色塊）"""
    h, w = len(S), len(S[0]); G = []
    for y in range(oh):
        row = []
        for x in range(ow):
            ps = [S[j][i] for j in range(y*h//oh, max(y*h//oh+1, (y+1)*h//oh)) for i in range(x*w//ow, max(x*w//ow+1, (x+1)*w//ow))]
            on = [p for p in ps if p]
            row.append(tuple(round(sum(p[k] for p in on)/len(on)) for k in range(3)) if len(on)*2 >= len(ps) else None)
        G.append(row)
    return G

def unlab(L, a, b):
    l, m, n = (L+.3963377774*a+.2158037573*b)**3, (L-.1055613458*a-.0638541728*b)**3, (L-.0894841775*a-1.291485548*b)**3
    o = (4.0767416621*l-3.3077115913*m+.2309699292*n, -1.2684380046*l+2.6097574011*m-.3413193965*n, -.0041960863*l-.7034186147*m+1.707614701*n)
    return tuple(max(0, min(255, round(255*(12.92*v if v <= .0031308 else 1.055*v**(1/2.4)-.055)))) for v in o)

def steps(G, step, kinds=9):
    """像素感：先依色相分材質，每種材質的明暗切成固定階。step 越大色塊越明顯"""
    L = [[lab(p) if p else None for p in r] for r in G]; P = [c for r in L for c in r if c]; P = P[::max(1, len(P)//3000)]
    d2 = lambda p, c: (p[1]-c[1])**2+(p[2]-c[2])**2
    C = [max(P, key=lambda p: p[1]**2+p[2]**2)]
    while len(C) < kinds: C.append(max(P, key=lambda p: min(d2(p, c) for c in C)))
    near = lambda p: min(range(len(C)), key=lambda i: d2(p, C[i]))
    for _ in range(6):
        g = [[] for _ in C]
        for p in P: g[near(p)].append(p)
        C = [tuple(sum(q[k] for q in x)/len(x) for k in range(3)) if x else c for x, c in zip(g, C)]
    K = [[(near(c), round(c[0]/step)) if c else None for c in r] for r in L]; acc = {}
    for rk, rl in zip(K, L):
        for k, c in zip(rk, rl):
            if k:
                a = acc.setdefault(k, [0, 0, 0, 0])
                for t in range(3): a[t] += c[t]
                a[3] += 1
    col = {k: unlab(a[0]/a[3], a[1]/a[3], a[2]/a[3]) for k, a in acc.items()}
    N = [[col[k] if k else None for k in r] for r in K]
    for c in col.values(): LABOF.setdefault(c, lab(c))
    return despeckle(N)

def shadow(G, depth, shape='box', pad=6):
    """把接地陰影畫進圖裡：單一層，範圍＝家具佔地（含桌腳、椅腳之間），四周外擴 2px。圖往下多 pad 列，腳底在 h-pad"""
    h, w = len(G), len(G[0]); foot = G[-max(6, min(40, depth)):]
    xs = [x for r in foot for x, p in enumerate(r) if p]; x0, x1 = min(xs), max(xs)
    cx, rx = (x0+x1)/2, (x1-x0)/2+3
    if shape == 'round': ry = max(5, depth*.38); bottom = h+pad-2; n = 2
    else: ry = (depth+pad-2)/2; bottom = h+pad-3; n = 8
    cy = bottom-ry
    N = [r[:] for r in G]+[[None]*w for _ in range(pad)]
    for y in range(h+pad):
        for x in range(w):
            if not N[y][x] and abs((x-cx)/rx)**n+abs((y-cy)/ry)**n < .97: N[y][x] = (14, 8, 6, 105)
    return N

def outline(G, width):
    """外輪廓統一為 width px 深色線，往內畫所以尺寸不變；細桿等窄處不加粗"""
    h, w = len(G), len(G[0]); D = [[0]*w for _ in range(h)]
    at = lambda M, x, y: M[y][x] if 0 <= x < w and 0 <= y < h else 0
    cur = {(x, y) for y in range(h) for x in range(w) if G[y][x]}; d = 0
    while cur:      # 每個像素離外緣幾層
        d += 1
        rim = {(x, y) for x, y in cur if any(n not in cur for n in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)))}
        for x, y in rim: D[y][x] = d
        cur -= rim
    N = [r[:] for r in G]
    for y in range(h):
        for x in range(w):
            d = D[y][x]
            if 0 < d <= width and max(at(D, x+i, y+j) for i in range(-width, width+1) for j in range(-width, width+1)) >= d+2:
                N[y][x] = OUTLINE[0]
    return N

def despeckle(G):
    """清掉和周圍顏色相近的單點雜訊；高對比的點（眼睛、高光）保留"""
    h, w = len(G), len(G[0])
    for _ in range(2):
        N = [r[:] for r in G]
        for y in range(h):
            for x in range(w):
                c = G[y][x]
                if not c: continue
                nb = [G[y+j][x+i] for j in (-1,0,1) for i in (-1,0,1) if (i or j) and 0 <= x+i < w and 0 <= y+j < h and G[y+j][x+i]]
                if c in nb or not nb: continue
                best, k = collections.Counter(nb).most_common(1)[0]
                if k >= 3 and dist(LABOF[c], LABOF[best])**.5 < .16: N[y][x] = best
        G = N
    return G

def report(out, id, info, warn, G):
    out.mkdir(parents=True, exist_ok=True)
    save(out/f'{id}.png', G); save(out/f'{id}_4x.png', G, 4, (196, 186, 170))
    info.update(id=id, status='REVIEW' if warn else 'PASS', warnings=warn, size=[len(G[0]), len(G)], colors=len({p for r in G for p in r if p}))
    (out/f'{id}.json').write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding='utf-8')
    print(info['status'], json.dumps(info, ensure_ascii=False)); return 1 if warn else 0

def find_neck(S):
    """脖子 = 身高 35~50% 之間最窄的一列；長髮蓋住脖子時回傳 None"""
    h = len(S); W = [sum(1 for p in r if p) for r in S]
    y = min(range(int(h*.35), int(h*.5)), key=lambda y: W[y])
    return y if W[y] < .6*max(W[:y]) else None

def join(top, bottom):
    """頭與身體以脖子中心對齊後上下接合"""
    mid = lambda r: (lambda xs: (xs[0]+xs[-1])/2)([x for x, p in enumerate(r) if p])
    shift = round(mid(top[-1])-mid(bottom[0])); lt, lb = max(0, -shift), max(0, shift)
    w = max(lt+len(top[0]), lb+len(bottom[0]))
    pad = lambda r, l: [None]*l+r+[None]*(w-l-len(r))
    return [pad(r, lt) for r in top]+[pad(r, lb) for r in bottom]

def taper(S):
    """側向家具上下應同寬：比較上、下各一段的寬度"""
    h = len(S); W = [(lambda xs: xs[-1]-xs[0]+1 if xs else 0)([x for x, p in enumerate(r) if p]) for r in S]
    mid = lambda a, b: sorted(W[int(h*a):int(h*b)])[int(h*(b-a))//2]
    top, low = mid(.06, .2), mid(.45, .65)
    return [f'上窄下寬（上 {top}、下 {low}，{top/low:.0%}），有透視。請重生並強調上下同寬'] if top < .93*low else []

def body(G):
    """人物脖子以下"""
    ys = [y for y, r in enumerate(G) if any(p[3] > 127 for p in r)]; cut = ys[0]+round((ys[-1]-ys[0]+1)*.44)
    return cut, collections.Counter(p[:3] for r in G[cut:] for p in r if p[3] > 127)

def match(a):
    F, G = load(a.front), load(a.other); (_, cf), (cut, co) = body(F), body(G); nf, no = sum(cf.values()), sum(co.values())
    line = lambda c: sum(c) < 110       # 輪廓線
    base = [c for c, n in cf.most_common() if n > .1*nf and not line(c)]
    odd = {c: min(base, key=lambda b: dist(lab(c), lab(b))) for c, n in co.items() if base and n > .06*no and cf[c] < .03*nf and not line(c)}
    if not odd: print('PASS 衣服顏色和正面一致'); return 0
    print('REVIEW 這些顏色正面沒有：', ', '.join(f'{c}→{b}（{co[c]/no:.0%}）' for c, b in odd.items()))
    if a.fix:
        G = [[(odd.get(p[:3], p[:3])+(p[3],) if y >= cut else p) if p[3] else None for p in r] for y, r in enumerate(G)]
        save(a.fix, G); print('已改成正面的顏色：', a.fix, '（放大看過再用）')
    return 1

def mirror(a):
    save(a.out, [[p if p[3] else None for p in r][::-1] for r in load(a.src)]); print('OK', a.out); return 0

def keep_width(name, t, w):
    """高度不動，把 spec.json 這個種類的寬度改成生成結果的寬度，佔地寬度等比例調整。"""
    old = t['w']; t['w'] = w
    if t.get('footprint'): t['footprint'][0] = max(8, min(w, round(t['footprint'][0]*w/old)))
    f = ROOT/'references/spec.json'; raw = json.loads(f.read_text(encoding='utf-8')); raw['types'][name] = t
    f.write_text(json.dumps(raw, indent=1, ensure_ascii=False), encoding='utf-8')
    print(f'已把 spec.json 的 {name} 寬度 {old}→{w}px' + (f"，佔地 {t['footprint']}" if t.get('footprint') else ''), file=sys.stderr)

def sprite(a):
    who = SPEC['characters'].get(a.type, {})
    t = SPEC['types'].get(who.get('type', a.type))
    if not t: raise SystemExit('FAIL 沒有這個種類，可用：'+' '.join([*SPEC['characters'], *SPEC['types']]))
    restrict('character' if t.get('canvas') or a.people else 'object', a.exclude+who.get('exclude', [] if a.type in SPEC['characters'] else ['pink', 'violet']), a.allow)
    S = isolate(cutout(load(a.src))); sh, sw = len(S), len(S[0])
    if t.get('fit') == 'longest': k = t['h']/max(sh, sw)
    else: k = t['h']/sh
    if k > .5: raise SystemExit(f'FAIL 原圖物件太小（高 {sh}px），請重生並讓物件佔滿畫面七成')
    warn = []; head = None
    front = SPEC['types'].get(t.get('side_of'))
    if front and t['h'] < front['w']: warn.append(f"側面長 {t['h']}px，比正面寬 {front['w']}px 短，看起來會太小，請調整 spec.json")
    if t.get('head'):
        neck = a.neck or find_neck(S)
        if not neck: warn.append('找不到脖子（長髮？），頭身比未校正，請用 --neck 指定下巴的 y（以去背後人物頂端為 0）')
        elif not .3 < neck/sh < .55: raise SystemExit('FAIL 頭身比差太多，請重生並強調 2.2 頭身')
    if t.get('head') and neck:
        head = [round(sh/neck, 2), round(t['h']/t['head'], 2)]; kh = t['head']/neck; kb = (t['h']-t['head'])/(sh-neck)
        H, e1 = resample(S[:neck], round(sw*kh), t['head'], SPEC['line_weight']); B, e2 = resample(S[neck:], round(sw*kb), t['h']-t['head'], SPEC['line_weight'])
        G = join(H, B); err = max(e1, e2)
        xs = [x for r in G for x, p in enumerate(r) if p]; G = [r[min(xs):max(xs)+1] for r in G]
    elif t.get('canvas') or a.flat:
        G, err = resample(S, max(1, round(sw*k)), max(1, round(sh*k)), SPEC['line_weight'])
    else:
        G, err = steps(soft(S, max(1, round(sw*k)), max(1, round(sh*k))), SPEC['shade_step']), 0
    G = outline(despeckle(G) if t.get('canvas') or a.flat else G, SPEC['outline_px'])
    if 'w' in t:
        dev = len(G[0])/t['w']-1
        if abs(dev) > .4: raise SystemExit(f"FAIL 寬 {len(G[0])}px，目標 {t['w']}px，差太多。重生時註明整體寬高比 {t['w']}:{t['h']}")
        if abs(dev) > SPEC['width_tolerance'] and a.keep_width: keep_width(who.get('type', a.type), t, len(G[0]))
        elif abs(dev) > SPEC['width_tolerance']: warn.append(f"寬 {len(G[0])}px，目標 {t['w']}px（{dev:+.0%}）。重生時註明整體寬高比 {t['w']}:{t['h']}，或加 --keep-width 採用生成的寬度")
    if err > .06: warn.append(f'顏色離色票偏遠（{err:.3f}），可能跑色，請看並排圖')
    w, h = len(G[0]), len(G); pivot = [w//2, h]
    if t.get('footprint') and not t.get('canvas') and a.shadow != 'none': G = shadow(G, t['footprint'][1], a.shadow)
    if t.get('canvas'):
        cw, chh = t['canvas']; px, py = t['pivot']
        if w > cw or h > py: raise SystemExit('FAIL 超出角色畫布')
        C = [[None]*cw for _ in range(chh)]
        for y in range(h): C[py-h+y][px-w//2:px-w//2+w] = G[y]
        G, pivot = C, [px, py]
    return report(Path(a.out), a.id, dict(type=a.type, body=[w, h], target=[t.get('w'), t['h']], pivot=pivot, footprint=t.get('footprint'), head_ratio_before_after=head, color_error=round(err, 3)), warn, G)

def opaque(R):
    R = [[p[:3] for p in r] for r in R]
    while R and sum(magenta(p) >= 70 for p in R[0]) > len(R[0])/2: R = R[1:]
    while R and sum(magenta(p) >= 70 for p in R[-1]) > len(R[0])/2: R = R[:-1]
    if not R: raise SystemExit('FAIL 整張都是洋紅')
    m = R[len(R)//2]; l, r = 0, len(m)
    while magenta(m[l]) >= 70: l += 1
    while magenta(m[r-1]) >= 70: r -= 1
    return [x[l:r] for x in R]

def paper(path, ow, oh, solo):
    """雙色花紋圖 -> 哪些像素是花紋（左半邊，之後會鏡射）。solo 只留中央圖案，可和素牆相鄰"""
    R = opaque(load(path)); h, w = len(R), len(R[0]); half = w//2
    if h < 2*oh or half < 2*ow: raise SystemExit('FAIL 花紋圖太小')
    L = []
    for y in range(oh):
        row = []
        for x in range(ow):
            ps = [R[j][i] for j in range(y*h//oh, (y+1)*h//oh) for i in range(x*half//ow, (x+1)*half//ow)]
            row.append(sum(lab(p)[0] for p in ps)/len(ps))
        L.append(row)
    v = sorted(p for r in L for p in r); lo, hi = v[len(v)//20], v[-len(v)//20]
    if hi-lo < .05: raise SystemExit('FAIL 花紋和底色太接近，請重生雙色花紋圖')
    M = [[p < (lo+hi)/2 for p in r] for r in L]
    if solo:
        st = [(0, y) for y in range(oh) if M[y][0]]+[(x, y) for y in (0, oh-1) for x in range(ow) if M[y][x]]
        while st:
            x, y = st.pop()
            if not (0 <= x < ow and 0 <= y < oh and M[y][x]): continue
            M[y][x] = False; st += [(x+i, y+j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
        # 沒碰到邊、但屬於角花的碎片：只留離中線較近的
        seen = set()
        for y in range(oh):
            for x in range(ow):
                if M[y][x] and (x, y) not in seen:
                    comp = []; q = [(x, y)]; seen.add((x, y))
                    while q:
                        a, b = q.pop(); comp.append((a, b))
                        for i in (a-1, a, a+1):
                            for j in (b-1, b, b+1):
                                if 0 <= i < ow and 0 <= j < oh and M[j][i] and (i, j) not in seen: seen.add((i, j)); q.append((i, j))
                    if max(p[0] for p in comp) < ow*.45 and (min(p[1] for p in comp) < oh*.2 or max(p[1] for p in comp) > oh*.8):
                        for a, b in comp: M[b][a] = False
    return M

def flat(G, tone):
    """素牆抹成單一牆色，去掉雲紋；頂飾正下方留一道深一階的陰影（光源正上方）"""
    ramp = [tuple(int(h[i:i+2], 16) for i in (0, 2, 4)) for h in SPEC['palette']['wall']]
    if tone == 'auto':
        c = collections.Counter(p for r in G for p in r).most_common(1)[0][0]
        k = min(range(len(ramp)), key=lambda i: dist(lab(c), lab(ramp[i])))
    else:
        if tone not in SPEC['palette']['wall']: raise SystemExit('FAIL --plain 色碼只能用：'+' '.join(SPEC['palette']['wall']))
        k = SPEC['palette']['wall'].index(tone)
    return [[ramp[max(0, k-1)] if y < 4 else ramp[k]]*len(G[0]) for y in range(len(G))]

def seam(a):
    """磁磚接縫檢查：左右（地板再加上下）邊緣接起來的落差，和圖內相鄰像素的平常落差比；並輸出拼好的預覽圖。"""
    G = [[(p[:3] if p else (0, 0, 0)) for p in r] for r in load(a.tile)]; h, w = len(G), len(G[0])
    d = lambda p, q: sum(abs(p[i]-q[i]) for i in range(3))/3
    col = lambda x0, x1: sum(d(G[y][x0], G[y][x1]) for y in range(h))/h      # 一整條直線的落差
    row = lambda y0, y1: sum(d(G[y0][x], G[y1][x]) for x in range(w))/w
    # 和圖內最明顯的一條線比：木板縫本來就是線，接縫只要不比它更明顯就看不出來
    res = {'左右接縫': col(w-1, 0)/max(max(col(x, x+1) for x in range(w-1)), 1)}
    if not a.wall: res['上下接縫'] = row(h-1, 0)/max(max(row(y, y+1) for y in range(h-1)), 1)
    bad = {k: v for k, v in res.items() if v > 1.0}
    nx, ny = (4, 1) if a.wall else (3, 3)
    out = Path(a.tile).with_name(Path(a.tile).stem+'_拼接預覽.png'); save(out, [r*nx for _ in range(ny) for r in G])
    msg = '、'.join(f'{k} {v:.1f} 倍' for k, v in res.items())
    if bad: print(f'REVIEW {msg}（和圖內最明顯的線相比，超過 1 倍就看得到接縫）。預覽：{out}'); return 1
    print(f'PASS {msg}。這項只抓得到明顯的接縫，一定要看預覽：圖案有沒有對齊、有沒有太明顯的重複特徵：{out}'); return 0

def wall(a):
    restrict('surface')
    R = opaque(load(a.src)); R0 = len(R); W, H = SPEC['wall']['size']; half = W//2
    need = round(R0*half/H)
    if a.paper and not a.plain: a.plain = 'auto'
    if R0 < 2*H: raise SystemExit('FAIL 原圖太小，牆面高度至少 448px')
    if need > len(R[0]): raise SystemExit('FAIL 原圖太窄，請生直式滿版的牆')
    x0 = (len(R[0])-need)//2; S = [r[x0:x0+need] for r in R]; warn = []
    if a.bands:
        ys = [0]+a.bands+[R0]
        if sorted(set(ys)) != ys: raise SystemExit('FAIL --bands 必須由上到下遞增且在圖內')
        G = []; es = []
        for i, (name, oh) in enumerate(SPEC['wall']['bands'].items()):
            restrict('surface', allow=() if name == '牆面' else ('gold',))      # 飾條可用古銅金，壁紙不行
            g, e = resample(S[ys[i]:ys[i+1]], half, oh); es.append(e)
            if a.plain and name == '牆面':
                g = flat(g, a.plain)
                if a.paper:
                    ramp = [tuple(int(h[j:j+2], 16) for j in (0, 2, 4)) for h in SPEC['palette']['wall']]; M = paper(a.paper, half, oh, a.solo)
                    g = [[ramp[max(0, ramp.index(p)-1)] if M[y][x] else p for x, p in enumerate(r)] for y, r in enumerate(g)]
            elif a.plain and name != '護牆板': g = [[collections.Counter(r).most_common(1)[0][0]]*half for r in g]      # 線板橫向拉齊
            G += g
        err = max(es)
    else:
        if a.plain or a.paper: raise SystemExit('FAIL --plain、--paper 要搭配 --bands')
        G, err = resample(S, half, H); warn.append('未提供 --bands，飾條高度未對齊，不同牆面可能接不齊')
    G = despeckle(G); G = [r+r[::-1] for r in G]      # 左右鏡射：接縫必定連續
    if err > .06: warn.append(f'顏色離色票偏遠（{err:.3f}）')
    return report(Path(a.out), a.id, dict(type='wall', color_error=round(err, 3)), warn, G)

def parquet(a, S, n):
    """4x4 格拼花原圖 -> 4 片 128px 地板。木塊邊就是接縫，不必鏡射"""
    if a.tones:
        bad = set(a.tones)-set(SPEC['palette'])
        if bad: raise SystemExit('FAIL 沒有這個色系：'+' '.join(bad))
        restrict('surface', [p for p in SPEC['palette'] if p not in a.tones], a.tones)
    s = len(S); N = 2*n; G = []; err = k = 0
    cut = [max(0, round((i-.5)*s/N)) for i in range(N)]+[s]      # 往左上偏半格，讓木縫落在每塊的第一條像素
    for y in range(N):
        row = []
        for x in range(N):
            v = collections.Counter()
            for j in range(cut[y], cut[y+1]):
                for i in range(cut[x], cut[x+1]):
                    c, e = snap(S[j][i]); v[c] += 1; err += e; k += 1
            row.append(v.most_common(1)[0][0])
        G.append(row)
    G = despeckle(G); err /= k; warn = []
    L = [[lab(p)[0] for p in r] for r in G]; mean = sum(map(sum, L))/N/N; B = n//2
    for i in range(0, N, B):
        if sum(L[i])/N > mean-.01 or sum(r[i] for r in L)/N > mean-.01: warn.append(f'第 {i//B+1} 條木塊邊線沒對齊格子，請重生或檢查 _repeat 圖'); break
    if err > .06: warn.append(f'顏色離色票偏遠（{err:.3f}）')
    out = Path(a.out); code = report(out, a.id, dict(type='floor', color_error=round(err, 3)), warn, G)
    for t in range(4): save(out/f'{a.id}-{t}.png', [r[t%2*n:t%2*n+n] for r in G[t//2*n:t//2*n+n]])
    save(out/f'{a.id}_repeat.png', [r*3 for r in G]*3); return code

def floor(a):
    restrict('surface')
    R = opaque(load(a.src)); n = SPEC['floor']['size']; s = min(len(R), len(R[0])); x0, y0 = (len(R[0])-s)//2, (len(R)-s)//2
    if s < 4*n: raise SystemExit(f'FAIL 原圖太小，地板至少 {4*n}px 見方')
    S = [r[x0:x0+s] for r in R[y0:y0+s]]
    if a.parquet: return parquet(a, S, n)
    G, err = resample(S, n//2, n//2); G = despeckle(G); G = [r+r[::-1] for r in G]; G = G+G[::-1]   # 四向鏡射
    code = report(Path(a.out), a.id, dict(type='floor', color_error=round(err, 3)), ['地板以鏡射做無縫，圖案會變對稱，務必看 _repeat 圖']+([f'顏色離色票偏遠（{err:.3f}）'] if err > .06 else []), G)
    save(Path(a.out)/f'{a.id}_repeat.png', [r*3 for r in G]*3, 2); return code

def lineup(a):
    items = []
    for p in [ROOT/'approved/player-down.png']+[Path(x) for x in a.src]:
        G = [[q[:3] if q[3] > 127 else None for q in r] for r in load(p)]
        G = [r for r in G if any(r)]; xs = [x for r in G for x, q in enumerate(r) if q]
        items.append([r[min(xs):max(xs)+1] for r in G])
    H = max(map(len, items))+20; L = [[(196, 186, 170)]*(sum(len(g[0])+16 for g in items)+16) for _ in range(H)]; x = 16
    for g in items:
        for y, r in enumerate(g):
            for i, q in enumerate(r):
                if q: L[H-10-len(g)+y][x+i] = q
        x += len(g[0])+16
    save(a.out, L, 2); print('OK', a.out); return 0

def prompt(a):
    p = SPEC['prompt']; who = SPEC['characters'].get(a.type)
    if who: a.desc = who['desc']; a.type = who['type']
    if not a.desc: raise SystemExit('FAIL 請提供英文外觀描述')
    room = SPEC['rooms'].get(a.room)
    if not room: raise SystemExit('FAIL 沒有這個房間，可用：'+' '.join(SPEC['rooms']))
    bg = (lambda x: x.replace('magenta #FF00FF', 'green #00FF00').replace('or magenta on', 'or green on')) if who and who.get('bg') == 'green' else (lambda x: x)
    if a.type in ('wall', 'floor'): shape = p[a.type]
    else:
        t = SPEC['types'].get(a.type)
        if not t: raise SystemExit('FAIL 沒有這個種類，可用：wall floor '+' '.join(SPEC['types']))
        shape = p['sprite'].replace('object', 'character' if t.get('canvas') else 'object')+(f" Overall silhouette width:height = {t['w']}:{t['h']}." if 'w' in t else '')+(' '+p['character'] if t.get('canvas') else '')
    c = '_character' if SPEC['types'].get(a.type, {}).get('canvas') else ''
    if getattr(a, 'edit', None) and not a.walk:
        if not c: raise SystemExit('FAIL --edit 只用在角色')
        shape = shape.replace(p['character'], p['walk_shape']); ident = p['edit_identity']; more = [a.edit]
    elif getattr(a, 'walk', None):
        if not c: raise SystemExit('FAIL --walk 只用在角色')
        v = a.view or 'front'
        shape = shape.replace(p['character'], p['walk_shape']); ident = p['walk_identity']; more = [p['walk'][v][a.walk]]+([a.edit] if a.edit else [])
    elif a.view:
        if not c: raise SystemExit('FAIL --view 只用在角色')
        if a.view == 'front': raise SystemExit('FAIL 正面不用 --view，直接生')
        shape = shape.replace(' facing the viewer', ''); ident = p['view_identity']; more = [p['view'][a.view]]
    else: ident = p['identity'] if who else p['style'+c].replace('{room}', room['colors']); more = [p['ortho']] if a.side else []
    if a.type in ('wall', 'floor'): ident += ' Never use red or wine as a large area.' if 'Never use red' not in ident else ''
    print(bg('\n'.join([f'Generate one image. Subject: {a.desc}.', shape, *more, ident, p['light'+c], p['avoid']]))); return 0

def main():
    P = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); s = P.add_subparsers(dest='cmd', required=True)
    q = s.add_parser('prompt'); q.add_argument('type'); q.add_argument('desc', nargs='?'); q.add_argument('--room', default='bedroom', help='決定用色：'+' '.join(SPEC['rooms'])); q.add_argument('--side', action='store_true', help='朝左、朝右的家具'); q.add_argument('--view', choices=['front', 'right', 'back'], help='角色轉向'); q.add_argument('--walk', choices=['1', '2', 'p'], help='角色走路影格：1、2 是左右腳交替，p 是雙腳併攏的經過姿勢'); q.add_argument('--edit', help='照參考圖重畫，只改這裡寫的地方（英文）')
    for n in ('sprite', 'wall', 'floor'):
        q = s.add_parser(n); q.add_argument('src'); q.add_argument('id'); q.add_argument('--out', required=True)
        if n == 'sprite': q.add_argument('--type', required=True); q.add_argument('--side', action='store_true', help='側向家具（目前不做額外檢查）'); q.add_argument('--keep-width', action='store_true', help='寬度和 spec 不同（未超過 40%%）時，高度不動、把 spec 的寬度改成生成結果，不重生'); q.add_argument('--neck', type=int); q.add_argument('--people', action='store_true', help='畫像、照片等含人臉的物件'); q.add_argument('--exclude', nargs='*', default=[], help='這件不准用的色系，例如 neutral'); q.add_argument('--allow', nargs='*', default=[], help='額外開放的色系，例如 leaf'); q.add_argument('--flat', action='store_true', help='舊做法：套色票的硬邊色塊'); q.add_argument('--shadow', choices=['box', 'round', 'none'], default='box', help='內建陰影形狀：方底家具 box、圓底 round、掛牆 none')
        if n == 'floor': q.add_argument('--parquet', action='store_true', help='4x4 格拼花原圖，不鏡射'); q.add_argument('--tones', nargs='*', default=[], help='只准用的色系，例如 floor_fine')
        if n == 'wall': q.add_argument('--bands', type=int, nargs=3); q.add_argument('--plain', nargs='?', const='auto', help='素牆：抹平壁紙雲紋'); q.add_argument('--paper', help='雙色花紋圖'); q.add_argument('--solo', action='store_true', help='只留中央花紋')
    q = s.add_parser('lineup'); q.add_argument('out'); q.add_argument('src', nargs='+')
    q = s.add_parser('match'); q.add_argument('front'); q.add_argument('other'); q.add_argument('--fix')
    q = s.add_parser('mirror'); q.add_argument('src'); q.add_argument('out')
    q = s.add_parser('seam'); q.add_argument('tile'); q.add_argument('--wall', action='store_true', help='牆面只檢查左右')
    a = P.parse_args(); return globals()[a.cmd](a)

if __name__ == '__main__':
    try: sys.exit(main())
    except SystemExit as e:
        if isinstance(e.code, str): print(e.code); sys.exit(2)
        raise
