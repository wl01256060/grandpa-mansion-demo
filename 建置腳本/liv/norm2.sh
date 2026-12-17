#!/bin/zsh
# 把 batch2.txt 列的客廳家具規格化到 家具生成/成品（寬度和 spec 不同時沿用生成結果）；已處理過的跳過，加 -f 全部重做
cd "${0:A:h}/../.."
while IFS='|' read -r id t sh fl ref d; do
  [ -f "家具生成/原圖/$id.png" ] || continue
  [ "$1" != "-f" ] && [ -f "家具生成/成品/$id.png" ] && continue
  echo -n "$id "; /usr/bin/python3 -B grandpa-art/scripts/asset.py sprite 家具生成/原圖/$id.png $id --type $t --shadow $sh ${=fl} --keep-width --out 家具生成/成品 2>&1 | tail -1 | cut -c1-120
done < 建置腳本/liv/batch2.txt
