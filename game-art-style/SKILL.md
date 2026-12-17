---
name: game-art-style
description: 為《爺爺還沒死》生成、重繪、校準、組裝與驗收像素角色、家具、道具、牆地板、Sprite Atlas、房間及 Demo。使用共同高精緻復古像素畫法、原生比例、場景獨立色票與光影、實際圖像參考和 Python 檢查。適用於新素材、既有素材變體、場景製作、跨帳號一致性測試；任何房間或場景請求先做完整室內設計，再鎖定遊戲比例及座標，以同一配置組裝美術及疊圖驗收，預設交付前端可照著搭建的真實比例配置圖及座標資料；不合格項必須進入有上限的修復與重驗流程。
---
# Game Art Style v1.7.0

## 執行規則
- 預設 Production Mode；Quick 僅精簡確認與報告，仍須必要尺寸、Alpha 驗收；Calibration 比較候選與統計。先讀取適用規範及真正圖片，不能只讀檔名或文字。使用者最新明確核准規格優先；不得自行覆寫核准原圖或既有場景資料。若缺少工具、參考、原圖或執行證據，明示缺項，標 NOT TESTED，不可假裝完成。
- 固定高精緻復古像素、清晰中偏大色塊、原生 1px、主要 1px 描邊（局部 2px）、材質適應深色輪廓、左上柔和主光、中等立體明暗、3–5 主要材質色階（可核准例外）。禁止模糊、平滑插畫、透視、等角投影、任意拉伸。本體 Alpha 0/255，透明材質與獨立 FX 例外。地圖軸水平，30° 正交俯視美術基準，yaw/roll 0；保留核准藝術修正與 64×64 地板，不將其當嚴格 3D 投影。
- 原生成人站立 150px（含鞋、不含影及留白）、2.1–2.5 頭身；牆高讀 scale.json（224px）；家具目標與容差讀 [比例資料庫](references/scale.json)。其他技術和設計細節讀 [共用規範](references/art-rules.md)。既有場景讀 [爺爺病房](scene-profiles/grandpa-bedroom.md)；其中舊床/頭試作數值非核准，最新尺寸優先；保留 256px 場景門洞與動線。舊版全文僅供追溯 [v1.1.1](references/legacy-v1.1.1.md)，衝突以本版為準。
- 參考圖依用途隔離，生圖前執行 [Blueprint & Reference Lock](references/blueprint-lock.md)，不得用舊尺寸素材控制幾何。
- 建立素材清單及設定檔（[模板](assets/templates/profiles.json)），鎖定目標尺寸、方向、占位、腳點、用途、狀態、材質、固定裝飾、互動拆件、碰撞、遮擋；完整場景先做室內設計，再定用途、動線、原生格局、色彩、光影。已有合格素材優先重用。先試 1–2 件，再分相似尺寸 2–3 件小批。
- 六段 Prompt 由 build_generation_prompt.py 綁定藍圖數值及參考用途；依工具能力選擇畫布，記錄實際傳入。不得用程式簡圖冒充正式美術。
- 實際量測原圖，保留原始 PNG；等比例最近鄰校正只能作候選並重驗，不得拉伸；背景/Alpha 修正保留前後檔案及方法，檢查輪廓。最多每件自動修正或重生 3 次；只處理不合格件，仍不合格時交最佳候選與原因。
- 依 [驗收與程式](references/qa.md) 執行六個 Python 模組，輸出真實數據、原生 1× 與 2×/4× 最近鄰預覽。尺寸、Alpha、像素、投影、材質、光影、拼接、動線分開判定；PASS、FAIL、REVIEW、NOT TESTED、N/A。僅所有必要項通過且使用者核准才列 Approved。程式統計不能代替美術人工核准。候選不得進正式 Atlas（可做明示候選測試 Atlas）。
- 正式 Atlas 保留原始 RGBA、6px 透明間距、不旋轉、不縮放、保留 Offset/Pivot；裁回逐像素驗證。以獨立 PNG 整數座標組裝 1:1，禁止讓生成器重畫成品來冒充組裝。依場景需要驗證碰撞、互動、遮擋、光影及動線；無引擎則標 NOT TESTED。
- 交付獨立素材、設定檔、manifest、layout、Atlas/座標、1:1 預覽、驗收報告與未完成項。場景交付結構見共用規範。
- 跨帳號測試依 [測試方案](references/cross-account.md)，本版尚未跨帳號驗證。版本變更需保留原始資料及候選、記錄變更；不擅自更新核准素材。
- 歷史 192px 校準記錄：[報告](assets/calibration/report.json)、[組裝圖](assets/calibration/room_1x.png)、[自測](assets/calibration/self-test.txt)。run_calibration.py 僅重現歷史校準，不得當現行驗收；人工視覺標記須另保存。不得把測試用候選 Atlas 或示意房間當可上線資產。


## 生圖執行關卡（所有生圖模式）
- 正式素材先生成分類藍圖及 Prompt 計畫；Concept 不要求原生藍圖。Architecture 先建立牆分層及地板週期藍圖。
- 完成必要參考與規格後，直接調用可用圖片生成工具，不以計畫文字替代。記錄實際調用、結果及原稿位置；沒有調用不得宣稱工具失敗。工具回傳圖片後才進行後製；若本回合只能生圖，交原稿並於下一回合續做。無工具或真實錯誤時明示實際限制，不捏造錯誤。
- 使用者要求只生圖時停止於原稿，不執行後製。續做時重用已有原稿，除非修復確實需要重生。

## 任務模式與現行流程
- Concept：明確只要概念時，交概念圖與設計意圖，不宣稱原生尺寸。Asset：單件或批量素材，執行適用比例、Alpha、視覺驗收，不要求房間 Demo。Architecture：建築模組及接合驗收。Room Production：房間名稱或完整場景預設走下列全流程。Quick 只減少報告，不跳過必要檢查；Calibration 只交候選。
- Project Lock：以 scale.json 為唯一現行尺寸及遊戲數值來源；舊校準、歷史文件、舊 PNG 不得覆蓋。讀 [遊戲設定](references/gameplay-v13.md)、[原生風格參考](golden-references/manifest.json)。舊 Demo 家具僅核准風格，不等於新版尺寸核准。
- Room Design First：讀 [室內設計](references/room-design-first.md)，先生成完整室內概念，再鎖唯一 layout.json；使用 [配置模板](assets/templates/locked-room-layout.json)，所有衍生圖及 Demo 同源。
- Architecture First：讀 [建築接合](references/architecture.md)，先讀 [模組生產](references/modular-production.md) 與 [像素鎖](references/pixel-style-lock.json)。先生成並驗收素牆、花紋牆、地板三個基礎模組；使用者核准後才衍生側牆、轉角、門框，再擴充家具。
- Sprite Production：讀 [家具比例關卡](references/furniture-scale-gate.md)，先明確執行 --mode pregen，再生圖、量測、執行 --mode verify；其他類型使用 blueprint.py。
- Scene Assembly：執行 render_locked_scene.py layout.json output_dir；讀 [前端交付](references/frontend-blueprint.md)，交配置圖、組裝圖、格線、疊圖、家具表、獨立 PNG、manifest、Atlas、可操作 HTML Demo、QA。缺件明示，不得假裝完成。
- Quality & Repair：讀 [品質閉環](references/quality-loop.md)。技術必要項 PASS；視覺逐項審查，分數僅診斷；使用者核准綁定完整交付版本。執行 quality_gate.py，按任務修復，每件最多三次、場景三輪，保護已核准素材。
- Delivery：展示真實比例配置圖；使用者核准前僅 READY_FOR_REVIEW 或 BLOCKED。保留原圖及修復紀錄。
