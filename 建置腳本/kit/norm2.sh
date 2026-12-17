#!/bin/zsh
# 把 家具生成/原圖/kt2-*.png 規格化到 家具生成/成品（依 batch2.txt 的種類、陰影、旗標）；已處理過的跳過，加 -f 全部重做
cd "${0:A:h}/../.."
while IFS='|' read -r id t sh fl ref d; do
  [ -f "家具生成/原圖/$id.png" ] || continue
  [ "$1" != "-f" ] && [ -f "家具生成/成品/$id.png" ] && continue
  /usr/bin/python3 -B grandpa-art/scripts/asset.py sprite 家具生成/原圖/$id.png $id --type $t --shadow $sh ${=fl} --out 家具生成/成品 2>&1 | tail -1 | cut -c1-260
done < 建置腳本/kit/batch2.txt
