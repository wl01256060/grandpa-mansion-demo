# 王琪琪走路影格合成（照像素遊戲的一般做法）：
#   頭、臉、上半身、頭髮都用同一張站姿（每格完全相同，不會跳），只有腰以下換成 AI 走路圖的腿。
#   6 格循環：踏地、下沉、經過（併腳）× 左右腳。上下起伏由 demo 程式做（0、下 1、上 1）。
#   頭髮：身體外側的髮尾比身體慢一格（垂直延遲＋左右擺），越接近髮尾動越多，最多 2px。
# 用法：/usr/bin/python3 -I 建置腳本/hero/compose_walk.py
import sys, json
sys.dont_write_bytecode = True
ROOT = __import__('os').path.abspath(__file__).split('/建置腳本/')[0]+'/'
sys.path.insert(0, ROOT+'grandpa-art/scripts'); import asset as A
D = ROOT+'角色測試/成品/'
op = lambda p: p is not None and (len(p) == 3 or p[3] > 0)
px = lambda p: (p if len(p) == 4 else (*p, 255)) if op(p) else None
CUT = 131                     # 192 畫布裡，這列以下換成走路圖的腿（站姿的頭髮、手在這之上結束）
LEGS = ['-w1', '-w1', '-wp', '-w2', '-w2', '-wp']
BOB = [0, 1, -1, 0, 1, -1]    # 身體上下（正＝往下）：踏地、下沉、經過
HAIR_Y = [BOB[i-1]-BOB[i] for i in range(6)]   # 頭髮慢一格
HAIR_X = {'down': [0, 1, 1, 0, -1, -1], 'up': [0, -1, -1, 0, 1, 1], 'right': [0, -1, -1, 0, -1, -1]}

def rows(im): return [y for y in range(len(im)) if any(op(p) for p in im[y])]
def hip_cx(im, y0, y1):
    xs = [x for y in range(y0, y1) for x in range(len(im[0])) if op(im[y][x])]
    return sum(xs)/len(xs)

def compose(d):
    st = A.load(D+'qq-%s.png' % d); H, W = len(st), len(st[0])
    top = rows(st)[0]
    crown = [x for y in range(top, top+25) for x in range(W) if op(st[y][x])]; cx = sum(crown)/len(crown)
    chin = top+45
    core = (cx-26, cx+26) if d != 'right' else (cx-12, W)   # 身體範圍；外側才是會飄的髮尾
    frames = []
    for i, lf in enumerate(LEGS):
        wk = A.load(D+'qq-%s%s.png' % (d, lf))
        sh = round(hip_cx(st, CUT, CUT+6)-hip_cx(wk, CUT, CUT+6))   # 腰對齊
        out = [[None]*W for _ in range(H)]
        for y in range(H):
            for x in range(W):
                if y < CUT:
                    p = px(st[y][x])
                    if p is None: continue
                    if y > chin and not (core[0] <= x <= core[1]):
                        w = min(1, (y-chin)/(CUT-chin))
                        nx, ny = x+round(HAIR_X[d][i]*w), y+round(HAIR_Y[i]*w)
                        if 0 <= nx < W and 0 <= ny < CUT: out[ny][nx] = p
                        continue
                    if out[y][x] is None: out[y][x] = p
                else:
                    sx = x-sh
                    if 0 <= sx < W: out[y][x] = px(wk[y][sx])
        for y in range(CUT):          # 髮尾移開留下的空洞用站姿補上，不會出現細縫
            for x in range(W):
                if out[y][x] is None and op(st[y][x]): out[y][x] = px(st[y][x])
        frames.append(out)
    return st, frames

def trim(im, X):
    ys = rows(im); xs = [x for x in range(len(im[0])) if any(op(im[y][x]) for y in range(len(im)))]
    return [[im[y][x] or (0, 0, 0, 0) for x in range(xs[0], xs[-1]+1)] for y in range(ys[0], ys[-1]+1)], X-xs[0]

piv = {}
for d in ['down', 'up', 'right']:
    st, frames = compose(d)
    t, _ = trim([[px(p) for p in r] for r in st], 0)
    fx = [x for y in range(len(t)-8, len(t)) for x, p in enumerate(t[y]) if p[3] > 0]
    xs0 = min(x for x in range(192) if any(op(st[y][x]) for y in range(192)))
    X = (min(fx)+max(fx))/2+xs0          # 站姿腳底中心在 192 畫布的 x
    for dd, flip in ((d, False), ('left', True)) if d == 'right' else ((d, False),):
        for k, im in [('', [[px(p) for p in r] for r in st])]+[('-%d' % i, f) for i, f in enumerate(frames)]:
            if flip: im = [r[::-1] for r in im]
            out, p = trim(im, (191-X) if flip else X)
            A.save(D+'琪琪-%s%s.png' % (dd, k), out, 1); piv[dd+k] = round(p)
json.dump(piv, open(D+'琪琪_pivot.json', 'w')); print(piv)
