# 建置腳本

這個資料夾放 demo 的建置、家具和材質的生成、總覽圖和規劃圖用的腳本。以前這些都放在系統暫存資料夾，重開機就可能消失，現在搬進專案了。

所有指令都在專案根目錄（`grandpa-not-dead/`）執行。

## 重建 demo

```bash
建置腳本/build_demo.sh
```

會重新產生 `grandpa-mansion-demo.html`。步驟依序是：

1. `kit/v38_before_kitchen.html`：客廳和病房的底稿
2. `kit/addkit.py`：加入廚房
3. `study/addstudy.py`：加入書房，前牆改成只畫牆頂，主角可以走到牆後
4. `map/addmap.py`：套用新整體地圖（從病房出發、橫向走廊、沒有捷徑）
5. `store/addstorage.py`：加入儲藏室
6. `hall/addhall.py`：加入前廳走廊與豪宅入口（走廊以下已整排下移 128，房間前牆和走廊之間是 224 高的走廊後牆）
7. `door/adddoor.py`：客廳、書房、廚房、儲藏室的門縮成 2 格（128px），加門框 door-frame（172×200，開口 128）

要調整某個房間的家具位置或搜索點，就改對應的 `add*.py` 裡的 `floor=[...]`（家具 id、中心 x、腳底 y、種類）和搜索點清單，再重建一次。

## 批次生成家具原圖

```bash
建置腳本/run_batch.sh 建置腳本/store/batch3.txt storage
```

- 會用到 ChatGPT 的額度。
- 已經存在的原圖（`家具生成/原圖/<id>.png`）會跳過，要重生就先把舊的移走。
- 清單每一行有兩種寫法：
  - `id|種類|陰影|英文說明`
  - `id|種類|陰影|旗標|參考圖|英文說明`：旗標可以填 `--side`；參考圖填相對專案根目錄的路徑，多張用空格分開。旗標和參考圖都可以空著。

生成完要再處理成成品：

```bash
python3 -B grandpa-art/scripts/asset.py sprite 家具生成/原圖/<id>.png <id> --type <種類> --shadow box --out 家具生成/成品
```

## 牆面、地板、整間房間圖

```bash
建置腳本/gen/one.sh sg-floor2
```

用 `gen/<key>/p.txt` 當描述、`gen/<key>/ref.png` 當風格參考，結果存到 `家具生成/原圖/<key>.png`。

## 總覽圖

```bash
python3 -I 建置腳本/liv/sheet.py h-curio h-jewel h-chest
```

把成品並排畫在 `建置腳本/liv/sheet.png`。

## 規劃圖

| 檔案 | 產出 |
|---|---|
| `kit/plan1.py` | 廚房的家具配置圖 |
| `study/plan1.py` | 書房的家具配置圖 |
| `store/plan1.py` | 儲藏室的家具配置圖 |
| `map/layout.py` | 整體地圖的距離試算 |
| `map/draw.py` | 整體地圖的配置圖 |

`store/ref/` 是從 `配置規劃/儲藏室_完整圖.png` 裁下來的每件家具參考圖。

## 擺放檢查

```bash
python3 -B grandpa-art/scripts/layout.py check 建置腳本/store/layout.json --sprites 家具生成/成品 --png 配置規劃/儲藏室_動線.png
```

`store/layout.json` 是儲藏室的家具位置和搜索點（從 `store/addstorage.py` 抄出來的）。改了 `addstorage.py` 的位置後，要一起更新這個檔再檢查。
