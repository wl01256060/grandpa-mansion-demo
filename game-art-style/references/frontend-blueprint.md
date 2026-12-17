# 前端真實比例配置交付 v1.3.1

## 觸發及流程
任何完整房間請求（例如「華麗現代病房」「客廳」）預設執行，不要求額外口令。先做完整室內概念，再定格局及原生配置，交由使用者確認美術；再產出缺少的 Sprite、實際組裝及測試。已有素材可直接組裝，但不擅自拉伸。未完成素材用明確標示的技術占位，不可冒充實際美術。單一 Sprite 請求只走素材流程；明確要求僅概念圖可例外。

## 共用世界規格
讀 scale.json 與 gameplay-v13.md。地板64×64、牆224、成人150、病房11×7（地板704×448，基本後牆畫布704×672）、病房門洞256。其他房間按用途獨立配置，不強制11×7。1920×1080、1.3×鏡頭、705px/s、90秒；不因鏡頭改原生尺寸。側牆前牆如增加畫布，另列尺寸及原點偏移。家具可見尺寸與碰撞占位分離，按資料庫目標，實際素材量測另記。

## 單一真相來源 layout.json
參考 assets/templates/frontend-layout.json。每個物件必有唯一 ID、asset_id、PNG 相對路徑（未有則 null）、原生畫布尺寸、可見 bbox、目標尺寸、左上 xy、局部 pivot、世界 anchor、footprint、collider、interaction、layer、sort_y、狀態與驗收。矩形一律 [x,y,w,h]，左上原點，x向右 y向下，寬高為像素，右下邊界不含。可見框與 pivot 使用 Sprite 本地座標；footprint、collider、interaction 使用場景世界座標。anchor = xy + pivot；未確定值填 null 並標候選，不得把 null 當作已驗證。碰撞非整張可見框。牆門洞、出生點、搜索及送禮點獨立記錄。床、爺爺、枕頭、被褥、前欄杆分別 ID，共用父組與相對位置。組裝腳本所需格式由同一 JSON 派生，不手動維護第二份配置。

## 固定交付
- scale_layout.png：原生 1× 精確配置圖，顯示實際 PNG 或清楚標記的占位框、150px 成人參考、64px 地板格、牆界、家具 ID、可見框、占位、碰撞、門洞與互動點；標籤如重疊則另做索引或加外側標註版，不改原生比例。另輸出 2× 最近鄰供閱讀。
- scene_preview.png：同一座標實際 PNG 組裝、無標註；不可用概念圖替代。
- scene_grid.png：與 scene_preview 完全相同的素材及配置，僅疊加格線。
- layout.json：上述完整原生座標；asset-manifest.json、家具尺寸表（CSV 或 Markdown）、獨立 PNG、候選或正式 Atlas 依原規範。
- demo.html：同一配置的可操作測試，16:9、1.3× 預設鏡頭；保留既有操作，實測後記錄。若未完成，明示。
- validation.json：逐項標 PASS/FAIL/REVIEW/NOT TESTED/N/A；區分配置幾何、Sprite 尺寸與 Alpha、圖像風格、碰撞動線、引擎測試。不可用配置 PASS 冒充美術 PASS。

## 驗收門檻
實際輸出圖像尺寸等於 layout.canvas；地板格與世界座標一致；成人可見高度150；家具可見 bbox 符合 scale.json 容差；每個 asset ID 對應實際 PNG 或明示占位；anchor 與 xy+pivot 相符；所有預覽及 Demo 同源。檢查碰撞、出口、送禮及搜索可達性，未實測標 NOT TESTED。配置變更須重新輸出所有衍生物。概念圖可額外提供 concept.png，但不得作為前端配置來源或取代必交項。使用者核准前僅為候選。
