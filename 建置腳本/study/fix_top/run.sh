#!/bin/zsh
# 書房 5 件頂面修正：以原圖為底局部重畫，輸出 家具生成/原圖/<id>-top.png（用 ChatGPT 額度）
cd "${0:A:h}/../../.."
for id in s2-humidor s2-safecab s2-credenza s2-chess s2-secretary; do
  extra=(); [ $id = s2-secretary ] && extra=(--ref grandpa-art/references/ref-side.png)
  /usr/bin/python3 -B grandpa-art/scripts/generate.py x $id-top --out 家具生成/原圖 --prompt-file 建置腳本/study/fix_top/$id.txt --front 家具生成/原圖/$id.png $extra 2>&1 | tail -1 &
  while [ $(jobs -r | wc -l) -ge 3 ]; do sleep 2; done
done; wait; echo ALLDONE
