# 王琪琪走路 10 格（照使用者給的走路參考，一張分格表生成 → cut_sheet.py 切格）打包成遊戲用圖：
#   角色測試/成品/琪琪-<方向>.png（站姿）、琪琪-<方向>-0..9.png（走路），朝左＝朝右鏡射，琪琪_pivot.json（腳底中心）。
#   正面、側面站姿改用分格表裡雙腳併攏的那格（STAND），頭和身形才會和走路一致。
import sys, json, shutil
sys.dont_write_bytecode = True; sys.argv = ['x']
R = __import__('os').path.abspath(__file__).split('/建置腳本/')[0]+'/'
sys.path.insert(0, R+'grandpa-art/scripts'); import asset as A
D = R+'角色測試/成品/'
STAND = {'down': 'qq-down-k0', 'right': 'qq-right-stand'}   # 正面用分格表雙腳併攏那格；側面用照分格表重畫的直立站姿（分格表裡沒有手腳都直的）；背面用原本的站姿
op = lambda p: p is not None and (len(p) == 3 or p[3] > 0)
px = lambda p: (p if len(p) == 4 else (*p, 255)) if op(p) else (0, 0, 0, 0)
def crown(im):
    ys = [y for y in range(192) if any(op(p) for p in im[y])]
    xs = [x for y in range(ys[0], ys[0]+20) for x in range(192) if op(im[y][x])]
    return sum(xs)/len(xs)
def trim(im):
    ys = [y for y in range(192) if any(op(p) for p in im[y])]; xs = [x for x in range(192) if any(op(im[y][x]) for y in range(192))]
    return [[px(im[y][x]) for x in range(xs[0], xs[-1]+1)] for y in range(ys[0], ys[-1]+1)], xs[0]
piv = {}
for d in ['down', 'up', 'right']:
    stand = A.load(D+'%s.png' % STAND[d]) if d in STAND else A.load(D+'qq-%s.png' % d)
    t, x0 = trim(stand)
    fx = [x for y in range(len(t)-8, len(t)) for x, p in enumerate(t[y]) if p[3] > 0]
    X = (min(fx)+max(fx))/2+x0                # 站姿腳底中心（192 畫布）
    off = X-crown(stand)                      # 腳底相對頭頂中心
    frames = [('', stand)]+[('-%d' % i, A.load(D+'qq-%s-k%d.png' % (d, i))) for i in range(10)]
    for dd, flip in ([(d, False), ('left', True)] if d == 'right' else [(d, False)]):
        for k, im in frames:
            im2 = [r[::-1] for r in im] if flip else im
            t, x0 = trim(im2); c = crown(im2)
            A.save(D+'琪琪-%s%s.png' % (dd, k), t, 1)
            piv[dd+k] = round(c-off-x0) if flip else round(c+off-x0)
json.dump(piv, open(D+'琪琪_pivot.json', 'w')); print(piv)
