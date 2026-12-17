# Cross-account acceptance (NOT TESTED)
Install the same skill.zip on both accounts; use fresh chats with no extra references or prior conversation. Record skill version, model/tool availability, actual attached reference IDs and file SHA256, exact prompt, run index, raw/corrected PNG, reports, and retries. If image tool cannot receive actual refs record blocker; do not compare as equivalent. Run each case independently three times per account (same prompt, no selecting best only). Do not require identical pixels for newly designed art; require all mandatory technical checks and human style review. For same approved asset variants preserve identity/pivot/palette. Keep output A and B separate until review.

## Copyable test commands
1. 使用 Game Art Style v1.2.0 Production Mode，生成復古胡桃木書桌 128×96 px，正面，黃銅把手，固定書本，可拾取文件獨立。實際讀取參考圖、輸出獨立 PNG 與完整驗收報告。
2. 使用同一 Skill，生成標準成人男性150px與女性150px，造型自訂，2.1–2.5頭身，正面，192×192畫布及指定腳點，輸出原圖、原生PNG與驗收報告。
3. 使用同一 Skill，生成三人沙發176×96、書櫃96×176；以場景獨立色票製作現代住宅版本，維持共用像素畫法，輸出各自驗收報告。
4. 使用同一 Skill，建立復古書房10×6格，使用64×64地板及224高後牆，先重用核准素材、缺件獨立生成，實際執行Atlas與1:1組裝，附2x/4x、layout、manifest、QA。
5. 使用同一 Skill，讀取原爺爺病房參考圖及設定檔，輸出既有房間的素材需求與比例配置；不覆寫原核准素材，保留256px門洞。

## Review rubric
Each run: dimensions, alpha, anchor and canvas, projection, pixel clusters, outline, material, palette, lighting, identity (where applicable), seam and assembly (where applicable), reference availability. Record PASS/FAIL/REVIEW/NOT TESTED/N/A per item; approval separate. Compare same-size crops side-by-side at 1x/4x, blind label A/B if possible. Technical pass target 100% mandatory checks; visual review must be accepted by both teammates; do not average away failure. Report first-attempt and after-retry pass rates separately. Retry maximum three per failed asset, preserving all attempts. If cross-account mismatch remains, refine references and prompt or use a shared approved asset rather than repeatedly generating. Test status remains NOT TESTED until both independent account reports exist.
