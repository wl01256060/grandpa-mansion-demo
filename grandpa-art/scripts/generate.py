#!/usr/bin/env python3
"""用 ChatGPT app 內建的 Codex 直接生一張原圖（會用到使用者的 ChatGPT 額度）。
  generate.py <種類或角色id> <id> --out <原圖資料夾> [--desc "<英文描述>"] [--room living] [--side] [--ref 額外參考圖...]
  --side 會自動在家具參考圖後面附上 references/ref-side.png（已定案的側向家具視角）。
  generate.py <角色id> <id> --out <原圖資料夾> --view right|back --front <正面原圖.png>
  generate.py <角色id> <id> --out <原圖資料夾> --edit "<只改的地方>" --front <原圖.png>（微調，例如睜眼）
  generate.py <角色id> <id> --out <原圖資料夾> --walk 1|2|p [--view front|right|back] --front <同方向的站姿原圖.png>（走路影格）
找不到 Codex 時會印出 Prompt 與參考圖，改成手動貼給生圖工具。"""
import argparse, json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]; REF = ROOT/'references'
SPEC = json.loads((REF/'spec.json').read_text(encoding='utf-8'))
CODEX = next((c for c in ('/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex', shutil.which('codex')) if c and Path(c).exists()), None)
HEAD = ('Use $imagegen (built-in image generation, not the API, no code drawing) to make exactly ONE image with the attached image(s) as reference. '
        'Pass the prompt below through unchanged. Then report the saved file path as the last line. Do nothing else; no retries or post-processing.\n\n')

P = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
P.add_argument('type'); P.add_argument('id'); P.add_argument('--out', required=True); P.add_argument('--desc'); P.add_argument('--room', default='bedroom')
P.add_argument('--side', action='store_true'); P.add_argument('--view', choices=['front', 'right', 'back']); P.add_argument('--walk', choices=['1', '2', 'p'], help='走路影格，1、2 是左右腳交替，p 是雙腳併攏的經過姿勢；--front 給同方向的站姿原圖'); P.add_argument('--edit', help='照 --front 的圖重畫，只改這裡寫的地方（英文），例如 "both eyes open"'); P.add_argument('--front'); P.add_argument('--ref', nargs='*', default=[], help='額外參考圖，例如同房間已核准的家具'); P.add_argument('--prompt-file', help='直接用這個檔案的 Prompt（例如走路分格表），參考圖用 --front 與 --ref'); P.add_argument('--dry', action='store_true', help='只印 Prompt，不生圖')
a = P.parse_args()
if (a.view or a.walk or a.edit) and not a.front: sys.exit('FAIL --view／--walk 要一起給 --front <原圖>')
cmd = [sys.executable, '-B', str(ROOT/'scripts/asset.py'), 'prompt', a.type]+([a.desc] if a.desc else [])+['--room', a.room]+(['--side'] if a.side else [])+(['--view', a.view] if a.view else [])+(['--walk', a.walk] if a.walk else [])+(['--edit', a.edit] if a.edit else [])
if a.prompt_file: text = Path(a.prompt_file).read_text(encoding='utf-8')
else:
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: sys.exit((r.stdout+r.stderr).strip())
    text = r.stdout
if a.ref: text += '\nThe last attached reference image may show parts of other objects at its edges: draw ONLY the main object, leave out anything else that is cut off at the edges of that image.\n'
if a.walk or a.edit or a.prompt_file: refs = [Path(a.front)] if a.front else []
elif a.view: refs = [Path(a.front), REF/'ref-directions.png']
elif a.type in SPEC['characters']: refs = [REF/'ref-character.png', REF/f'characters/{a.type}.png']
elif SPEC['types'].get(a.type, {}).get('canvas'): refs = [REF/'ref-character.png']
else: refs = [REF/'ref-furniture.png']+([REF/'ref-side.png'] if a.side else [])
refs += [Path(x) for x in a.ref]
for f in refs:
    if not f.exists(): sys.exit(f'FAIL 找不到參考圖 {f}')
if a.dry or not CODEX:
    print('' if a.dry else '找不到 Codex，請手動生圖。', '參考圖（依序）：', *map(str, refs)); print(text); sys.exit(0 if a.dry else 2)
with tempfile.TemporaryDirectory() as d:
    last = Path(d)/'last.txt'
    subprocess.run([CODEX, 'exec', '--skip-git-repo-check', '--sandbox', 'workspace-write', '-C', d]+[x for f in refs for x in ('-i', str(f.resolve()))]+['-o', str(last), '-'], input=HEAD+text, text=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    hit = re.findall(re.escape(str(Path.home()/'.codex/generated_images'))+r'/[^`\s]+\.png', last.read_text() if last.exists() else '')
if not hit: sys.exit('FAIL 沒有生出圖，可能是額度用完或 Codex 沒登入')
out = Path(a.out); out.mkdir(parents=True, exist_ok=True); shutil.copy(hit[-1], out/f'{a.id}.png'); print('OK', out/f'{a.id}.png')
