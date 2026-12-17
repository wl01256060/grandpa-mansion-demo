# 家具比例驗收 v1.3.2
先鎖定 scale.json，建立場景 layout，生成獨立素材後執行以下命令，成功才可進正式組裝（仍需其他 QA 及人工核准）。
`python scripts/furniture_scale_sheet.py manifest.json output_dir`
manifest 格式見 assets/templates/furniture-scale-manifest.json。路徑相對 manifest；surface_y 是去除透明留白後從頂端到家具正面使用面前緣的整數 y，使用面高度是可見框底到此前緣的垂直圖像距離，不是3D世界高度。人工確認腳點與使用面；有陰影先分離。未標記不可推算 PASS。現行使用面容差暫定 ±4px，待使用者核准；尺寸依原資料庫 ±2px。家具外框尺寸與使用面分開，所有圖使用相同原生倍率，2x 僅最近鄰。失敗退出碼2；不得將 BLOCKED 報告當正式成品。

## v1.7.0 生圖前後分流
`python scripts/furniture_scale_sheet.py manifest.json out --mode pregen`：path 可為 null，必須提供實際 150px 成人基準，輸出每件獨立 1x/2x PNG 與 比例計畫（`pregen_scale_plan.json`）。
`python scripts/furniture_scale_sheet.py manifest.json out --mode verify`：預設亦為 verify；空清單、缺圖不得通過。使用面保留既有圖像距離定義及暫定 ±4px，不冒充 3D 高度；若腳點不適用可見框底，先人工確認投影與錨點，不得核准錯誤量測。新版 quality_gate 只接受 VERIFY 報告。讀 blueprint-lock.md。
