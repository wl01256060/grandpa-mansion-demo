# Blueprint & Reference Lock v1.7.0
正式素材先讀 scale.json，鎖定設計及方向，再執行分類藍圖。家具見 furniture-scale-gate.md；角色 `python scripts/blueprint.py character out --width 72`（成人寬度為候選，須在資料庫範圍內）；牆 `python scripts/blueprint.py architecture out --type patterned_wall`；地板 `python scripts/blueprint.py tile out`（128px 候選週期）。藍圖只作幾何參考，不是美術。角色變體、道具、特殊門窗需另依 scale.json 鎖定規格及製作適用藍圖，不套成人或家具尺寸。地板木板設計另鎖定，不由格線推定。
每件獨立 1x/2x 藍圖，家具另以實際角色為錨；占位另畫平面。target_rect 是預期範圍，非裁切命令。生成後重新量測 Alpha bbox、接地與使用面，只有畫布配準且確認物件未越界才可按預期框裁切。禁止非等比拉伸。
參考圖用途分流：geometry 僅現行藍圖或另經現行尺寸、方向、占位及使用面核准的原圖；style/material 取局部筆觸，不傳完整舊輪廓；design 只作造型，不作尺寸。候選不得當核准風格，僅校準；場景參考遵守 scope。10% 長寬比不足以核准幾何。實際檢視 crop，排除其他輪廓、標註、背景；不得自行擴張權限。
`python scripts/build_generation_prompt.py plan.json profile.json out --id desk`（非家具省略 id）。profile 包含 scene_style、design、references（每項 id、role、crop=[left,top,right,bottom]；style/material 必填）。使用當前場景資料填寫，核對方向、材質及設計。輸出六段 Prompt、計畫、參考清單及待執行紀錄。畫布比例是建議，工具不支援則記錄實際尺寸；不得聲稱已傳入無法傳入的圖。實際調用後另記結果、實際參考及原稿 hash。若工具無法接受必要藍圖，標 NOT TESTED，候選不可冒充完整流程。
修復先比較絕對與相對偏差、結構、錨點；6px 不是通用容差。局部修復不得破壞使用面或風格，保留原稿並重驗；建築仍精確尺寸。每件最多三次。保留既有技術、視覺及使用者核准關卡。
