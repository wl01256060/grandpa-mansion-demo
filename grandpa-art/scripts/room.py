#!/usr/bin/env python3
"""整間房間流程：先生成一張完整房間圖當藍本，再逐件生成家具、照圖擺放。
  room.py prompt <房間> <清單.txt> [--door "<門的位置，英文>"]          印出整間房間圖的 Prompt
  room.py gen    <房間> <清單.txt> <id> --out <原圖資料夾> [--door ...]  用 Codex 生整間房間圖（用到 ChatGPT 額度）
  room.py crop   <房間圖.png> <框.txt> --out <參考圖資料夾>              依框裁出每件家具的參考圖
  room.py place  <框.txt> --floor <地板上緣y> <地板下緣y> --x <房間左緣x> <房間右緣x> --room <寬> <深>
                                                                       把框換算成遊戲房間座標（中心 x、腳底 y）
清單.txt：每行一件家具的英文外觀描述，可在描述後面加「 @left」「 @right」標出靠左牆朝右、靠右牆朝左。
框.txt：每行「名稱 x0 y0 x1 y1」（房間圖上的像素座標，框要貼緊，不要框到旁邊的東西）。"""
import argparse, json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]; REF = ROOT/'references'
SPEC = json.loads((REF/'spec.json').read_text(encoding='utf-8'))
CODEX = next((c for c in ('/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex', shutil.which('codex')) if c and Path(c).exists()), None)
HEAD = ('Use $imagegen (built-in image generation, not the API, no code drawing) to make exactly ONE image with the attached image as style reference. '
        'Pass the prompt below through unchanged. Then report the saved file path as the last line. Do nothing else; no retries or post-processing.\n\n')

def items(path):
    out = []
    for line in Path(path).read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if not line or line.startswith('#'): continue
        side = 'right' if line.endswith('@left') else 'left' if line.endswith('@right') else None
        line = re.sub(r'\s*@(left|right)$', '', line)
        if side == 'right': line += ', standing against the left wall and facing right'
        if side == 'left': line += ', standing against the right wall and facing left'
        out.append(line)
    if not out: sys.exit('FAIL 清單是空的')
    return out

def prompt(room, listfile, door):
    r = SPEC['rooms'].get(room) or sys.exit('FAIL 沒有這個房間：'+' '.join(SPEC['rooms']))
    things = '; '.join(items(listfile))
    return (
        'Generate one image: a complete game room, landscape about 10:7, in exactly the same camera, scale, pixel-art rendering and line weight as the attached room (same game): '
        'a top-down three-quarter view where the back wall is seen straight on as a flat elevation across the top third, the floor fills the rest, and the side walls and front wall are shown only as thin wall-top trims framing the room. '
        f'Room colors: {r["colors"]}. '
        + (f'{door}. ' if door else '') +
        f'Contents, arranged naturally and casually scattered at different depths, some pieces partly overlapping others in front and behind, never lined up in a row, leaving a free walking path through the room: {things}. '
        'Furniture standing against the left wall faces right and furniture against the right wall faces left; sideways furniture is seen in the same three-quarter top-down camera, its top surface visible. Everything else faces the viewer. Parallel projection with NO perspective and no vanishing point: every table top, cabinet top and rug is a rectangle whose back edge is as wide as its front edge. '
        'No large red areas. '
        'Style: retro luxury pixel art, soft shading built from visible stepped pixel clusters (neither smooth airbrushed gradients nor harsh bands), crisp small details, warm soft indoor light.\n'
        'Do not include text, labels, letters, UI, people, characters, vignette, heavy glow, dithering, noise or magenta.')

def gen(a):
    text = prompt(a.room, a.list, a.door)
    if not CODEX: print('找不到 Codex，請手動生圖。參考圖：', REF/'ref-room.png'); print(text); sys.exit(2)
    with tempfile.TemporaryDirectory() as d:
        last = Path(d)/'last.txt'
        subprocess.run([CODEX, 'exec', '--skip-git-repo-check', '--sandbox', 'workspace-write', '-C', d, '-i', str(REF/'ref-room.png'), '-o', str(last), '-'],
                       input=HEAD+text, text=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        hit = re.findall(re.escape(str(Path.home()/'.codex/generated_images'))+r'/[^`\s]+\.png', last.read_text() if last.exists() else '')
    if not hit: sys.exit('FAIL 沒有生出圖，可能是額度用完或 Codex 沒登入')
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True); shutil.copy(hit[-1], out/f'{a.id}.png'); print('OK', out/f'{a.id}.png')

def boxes(path):
    B = []
    for line in Path(path).read_text(encoding='utf-8').splitlines():
        p = line.split()
        if len(p) == 5 and not line.startswith('#'): B.append((p[0], *map(int, p[1:])))
    return B

def crop(a):
    sys.path.insert(0, str(ROOT/'scripts')); import asset as A
    G = A.load(a.image); out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    for name, x0, y0, x1, y1 in boxes(a.boxes):
        if x1 <= x0 or y1 <= y0: sys.exit(f'FAIL {name} 的框不對')
        A.save(out/f'{name}.png', [r[x0:x1] for r in G[y0:y1]]); print('OK', out/f'{name}.png', f'{x1-x0}x{y1-y0}')
    print('請打開裁好的圖看一下：框到旁邊的東西，生成時可能會一起畫進去，就把框縮小再裁一次。')

def place(a):
    (f0, f1), (rx0, rx1), (W, D) = a.floor, a.x, a.room
    print('名稱  中心x  腳底y  （房間座標；腳底 0 是後牆、%d 是前牆）' % D)
    for name, x0, y0, x1, y1 in boxes(a.boxes):
        cx = round(((x0+x1)/2-rx0)/(rx1-rx0)*W); feet = round(max(0, y1-f0)/(f1-f0)*D)
        print(f'{name}  {cx}  {min(feet, D)}')

P = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); S = P.add_subparsers(dest='cmd', required=True)
q = S.add_parser('prompt'); q.add_argument('room'); q.add_argument('list'); q.add_argument('--door')
q = S.add_parser('gen'); q.add_argument('room'); q.add_argument('list'); q.add_argument('id'); q.add_argument('--out', required=True); q.add_argument('--door')
q = S.add_parser('crop'); q.add_argument('image'); q.add_argument('boxes'); q.add_argument('--out', required=True)
q = S.add_parser('place'); q.add_argument('boxes'); q.add_argument('--floor', type=int, nargs=2, required=True); q.add_argument('--x', type=int, nargs=2, required=True); q.add_argument('--room', type=int, nargs=2, required=True)
a = P.parse_args()
if a.cmd == 'prompt': print(prompt(a.room, a.list, a.door))
elif a.cmd == 'gen': gen(a)
elif a.cmd == 'crop': crop(a)
else: place(a)
