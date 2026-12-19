#!/bin/zsh
# 生成搜索後的家具圖（ChatGPT Codex，會用到額度）。已存在的原圖會跳過，3 張同時跑。
cd "${0:A:h}/../.."
one(){ local id=$1 src=${1%-s}; [ -f 家具生成/原圖/$id.png ] && { echo "skip $id"; return; }
  /usr/bin/python3 -B grandpa-art/scripts/generate.py furniture $id --out 家具生成/原圖 --prompt-file 建置腳本/search/prompts/$id.txt --front 家具生成/成品/${src}_4x.png 2>&1 | tail -1; }
for f in 建置腳本/search/prompts/*.txt; do id=${f:t:r}; while [ $(jobs -r | wc -l) -ge 3 ]; do sleep 2; done; one $id & done; wait; echo ALLDONE
