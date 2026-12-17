# v1.6.0 品質閉環

## 製作順序
1. 鎖定完整概念、實際參考圖、材質色票、主光方向、像素顆粒及描邊。記錄來源與雜湊；不得以文字冒充實圖。
2. Architecture First：先做牆、地板、門窗、護牆、柱、踢腳、陰影與固定建築飾件；以原生格局組裝並檢查接縫及動線。完整背景須有來源及分層清單，不能把含家具的概念圖當空底圖。
3. Scene Decomposition：按焦點、功能組群拆件（例如壁爐與書櫃、沙發與茶几、窗與窗簾）；固定裝飾可合併但尺寸計算須一致；可互動物件獨立。先製作一個代表性組群並校準，再擴充其他組群。禁止將已知失敗素材不經修復當新版成品。
4. 執行既有家具比例、Alpha、像素、圖磚、Atlas、同源渲染檢查。使用真實150px人物作同比例參考。保留原始圖片，最近鄰等比例校正後重驗；不可非等比拉伸，不可改目標尺寸掩蓋失敗。
5. 依 `quality_gate.py` 修復計畫操作：尺寸差異需針對寬高比例重生；使用面缺值先人工量測，錯誤則修正輪廓；風格不符重新使用鎖定參考；建築缺件補素材；布局問題修改唯一 JSON 並重出全部衍生檔案。每次實際修復記錄 asset ID、原因、原/新 SHA256、方法、實測值、結果。最多每件三次、場景三輪，不能虛構嘗試。
6. 同源重渲染後比對概念意圖與實際場景；必須檢查完整建築、焦點、家具組群、裝飾、材質、光影、視角、描邊、像素密度、遮擋、動線。實玩驗證碰撞、互動、鏡頭、速度、時間；未測標 NOT TESTED。

## 評分與交付
使用 assets/templates/quality-review.json。三組各五項，每項0~20（20完全符合，15輕微差異，10明顯差異，5嚴重差異，0缺失）。每項附具體圖片名稱/區域及判斷依據，未檢查填 null；不得自行虛構分數或使用者批准。分數僅診斷，不設90分硬門檻；每項需明確 PASS 與理由；任何必要技術檢查不 PASS 都阻擋。此分數是有證據的人工/視覺審查，不是自動客觀量測。使用者未核准只能 READY_FOR_REVIEW；使用者核准需記錄對應場景版本。腳本只讀報告及生成任務，不會自行生成圖片。修復達上限或工具不可用時交候選及阻礙，不保證每次能達標。

Evidence format: {"path":"relative/to/review.json","sha256":"actual file hash"}. List every delivered sprite, layout, reference image, preview, demo and technical report in delivery_files using this format. Compute bundle_sha256 from Python hashlib.sha256(json.dumps(sorted([(e['path'],e['sha256']) for e in delivery_files]),ensure_ascii=False).encode()).hexdigest(). Do not include review or approval itself in the bundle (avoid circular hash). Recompute after any change; obtain fresh review and explicit user approval for that digest. Record actual user approval in a separate evidence file. File existence and hash do not prove visual quality or authenticity of user approval; never invent either.
