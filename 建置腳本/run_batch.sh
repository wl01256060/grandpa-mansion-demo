#!/bin/zsh
# 批次生成家具原圖（ChatGPT 的 Codex，會用到額度）。已存在的原圖會跳過，3 張同時跑。
# 用法：建置腳本/run_batch.sh <清單.txt> <房間：living|kitchen|study|storage>
# 清單每行：id|種類|陰影|說明
#       或：id|種類|陰影|旗標(例如 --side，可空)|參考圖(相對專案的路徑，空格分隔，可空)|說明
LIST="${1:A}"; ROOM="$2"
[ -f "$LIST" ] && [ -n "$ROOM" ] || { echo "用法：$0 <清單.txt> <房間>"; exit 1; }
cd "${0:A:h}/.."
one(){
  local l="$1" id t sh fl ref d; local n=$(( $(print -r -- "$l" | tr -cd '|' | wc -c) ))
  if [ $n -ge 5 ]; then IFS='|' read -r id t sh fl ref d <<< "$l"; else IFS='|' read -r id t sh d <<< "$l"; fl=""; ref=""; fi
  [ -f "家具生成/原圖/$id.png" ] && { echo "skip $id"; return; }
  /usr/bin/python3 -B grandpa-art/scripts/generate.py $t $id --out 家具生成/原圖 --desc "$d" --room "$ROOM" ${=fl} ${ref:+--ref} ${=ref} 2>&1 | tail -1
}
while IFS= read -r l; do [ -z "$l" ] && continue; while [ $(jobs -r | wc -l) -ge 3 ]; do sleep 2; done; one "$l" & done < "$LIST"; wait; echo ALLDONE
