#!/bin/zsh
# 牆面、地板、整間房間圖：用 建置腳本/gen/<key>/p.txt 當描述、ref.png 當風格參考，結果存到 家具生成/原圖/<key>.png
# 用法：建置腳本/gen/one.sh <key>
D="${0:A:h}/$1"; ROOT="${0:A:h:h:h}"
[ -f "$D/p.txt" ] || { echo "找不到 $D/p.txt"; exit 1; }
/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex exec --skip-git-repo-check --sandbox workspace-write -C "$D" -i "$D/ref.png" -o "$D/last.txt" - < "$D/p.txt" > "$D/log.txt" 2>&1; rc=$?
f=$(grep -oE '/Users/[^` ]+/\.codex/generated_images/[^` ]+\.png' "$D/last.txt" | tail -1)
[ -n "$f" ] && cp "$f" "$ROOT/家具生成/原圖/$1.png"
echo "$1 rc=$rc $f"
