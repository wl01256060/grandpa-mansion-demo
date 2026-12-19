# 各房間定位與已用家具

規劃新房間或新家具前先讀這份：
- 家具要符合房間的定位，以及「這個有錢家庭真的會放什麼」。
- 新房間的家具不能和下表其他房間的重複。

做完一個房間後，要更新這份清單，`id` 寫在括號裡。

## bedroom 病房
**定位：** 爺爺臥病的主臥，遊戲從這裡開始。病床旁有醫療用品，其餘是原本的臥室家具。

**已用：** 單人床、毯子、書櫃、矮櫃、床頭櫃、邊桌、落地鐘、兩款扶手椅（灰朝右、藍朝左）、三人沙發、立燈、壁燈、盆栽（plant，已不放病房）、地毯、畫像（portrait，已不放病房）、監測器、點滴架、窗戶、床尾凳、輪椅、茶几、地球儀、花架、小玉樹盆栽（b2-smallplant，2026-12-19 核准）、湖景油畫（b2-painting，2026-12-19 核准）

病房牆上原本的家族照（畫像 portrait）換成湖景油畫 b2-painting（垂柳、石橋、遠山，沒有人物，110×68），同樣由 `建置腳本/bed/addbedplant.py` 替換。牆上掛畫不要用有人物的照片或畫。

病房左下角原本的大盆栽 plant 會擋住律師，換成小玉樹盆栽 b2-smallplant（青花小盆、矮雕花木座，62×84），由 `建置腳本/bed/addbedplant.py` 在建置時替換。病房角落靠近人物的擺設要矮小，不要擋到人物。

## living 客廳
**定位：** 豪宅客廳，家人聚會、收禮的地方，要明亮。

**已用（2026-12-17 整間重做，lv2-）：** 胡桃木直立鋼琴（lv2-piano，琴譜、相框、繡球花）、拉扣琴凳（lv2-bench）、雕花電視矮櫃（lv2-console，電視、喇叭、相框）、雕花木座魚缸（lv2-aquarium）、灰藍絲絨拉扣沙發（lv2-sofa，背面）、大理石茶几（lv2-coffee，青瓷茶具、月餅、雜誌）、奶油藍花紋地毯（lv2-rug，平鋪不加陰影）、奶油色皮扶手椅（lv2-armchair 靠左牆朝右、lv2-armchair2 鏡像靠右牆朝左）、綠絨麻將桌連四椅（lv2-mahjong）、奶油色按摩椅和熱敷墊（lv2-massage）、銅落地燈（lv2-lamp）、青花盆棕櫚（lv2-palm）、雕花圓邊几（lv2-sidetable，懷錶、眼鏡、小花瓶）、貓窩和橘貓、逗貓棒、貓碗（lv2-catbed）、禮盒和禮袋（lv2-gifts）、山水油畫（lv2-painting）、灰藍綁帶窗簾窗戶（lv2-window）、銅壁燈（lv2-sconce）、人氣獎狀（lv2-award）

**已退役（舊客廳，不再使用）：** 側放沙發、電視櫃、魚缸、直式茶几、客廳地毯、鋼琴和琴凳、酒櫃、留聲收音機、按摩椅、腳凳、舊皮箱、落地燈、高盆栽、花瓶桌、壁燈、油畫、窗戶、貓床、貓碗、逗貓棒、伴手禮袋、禮盒、雜誌、麻將桌（含 lv-mahjong2、lv18-aqua2、lv-trunk2）


山水畫改用縮小版 lv2-painting-s（140×80，2026-12-19 核准），往上掛，和電視之間留空；原尺寸 lv2-painting 已不放客廳。

**搜索後（2026-12-19 核准，10 件，`-open`）：** 茶几 lv2-coffee-open（茶具被翻動）、電視櫃 lv2-console-open（抽屜拉開）、琴凳 lv2-bench-open（凳面掀開）、魚缸 lv2-aquarium-open（下櫃門打開）、禮物堆 lv2-gifts-open（禮盒打開）、鋼琴 lv2-piano-open（琴蓋掀開）、沙發 lv2-sofa-open（左邊抱枕整顆浮在椅背上方）、扶手椅 lv2-armchair-open（毛毯浮起）、圓邊几 lv2-sidetable-open（抽屜拉開）、麻將桌 lv2-mahjong-open（牌被打亂）。
## kitchen 廚房
**定位：** 明亮的大廚房兼餐廳。

**已用（2026-12-17 整間重做，kt2-）：** 鼠尾草綠冰箱櫃（kt2-fridge）、農舍水槽長櫃（kt2-sink，碗架、盆栽）、奶油色爐台（kt2-stove，銅鍋、平底鍋）、玻璃碗盤櫃（kt2-hutch，青花瓷）、大理石中島（kt2-island，水果、砧板、攪拌機）、草編吧檯椅（kt2-stool，背面）、黃銅茶車（kt2-trolley）、農舍餐桌（kt2-table，桌巾、牡丹、蒸籠）、溫莎餐椅正面（kt2-chairfront）、溫莎餐椅側面（kt2-chairside 朝右、kt2-chairside2 朝左）、米缸醃菜甕（kt2-crocks，左牆）、小圓桌水缸（kt2-watertable，右牆）、蔬果竹籃（kt2-baskets）、琺瑯垃圾桶（kt2-bin）、綁帶窗簾窗戶（kt2-window2）、開放層板（kt2-shelves）、抽油煙機和銅杓（kt2-hood）、銅掛鐘（kt2-clock）、條紋長地毯（kt2-rug，平鋪不加陰影）

**搜索後（2026-12-19 核准，10 件，`-open`）：** 爐台 kt2-stove-open（烤箱門打開）、碗盤櫃 kt2-hutch-open（下櫃門打開）、冰箱 kt2-fridge-open（門打開）、竹籃 kt2-baskets-open（蓋布掀開）、水槽櫃 kt2-sink-open（櫃門打開）、中島 kt2-island-open（兩扇櫃門打開）、米缸 kt2-crocks-open（木蓋浮起）、水缸 kt2-watertable-open（蓋子拿掉）、垃圾桶 kt2-bin-open（蓋子掀開）、茶車 kt2-trolley-open（下層盒子打開）。

**已退役（舊 k-，不再使用）：** 爐台、抽油煙機、流理台、水槽、冰箱、中島、餐桌、餐椅兩款、高腳凳、碗櫃、食物櫃、香料架、飲水機、米缸、茶車、回收桶

## study 書房
**定位：** 爺爺做生意的書房，沉穩但不陰暗。

**已用（2026-12-16 整間重做，s2-）：** 雙段書牆和移動梯（s2-bookwall）、書畫矮櫃（s2-credenza，筆架、硯台、玉紙鎮）、玻璃榮譽櫃（s2-trophy）、藏保險箱的櫃子（s2-safecab）、合夥人大書桌（s2-desk，算盤、轉盤電話）、焦糖皮老闆椅（s2-bosschair）、綠絨客椅（s2-guestchair，背面）、大理石圓棋桌（s2-chess）、青花鼓凳（s2-drum）、鳥籠架（s2-birdcage）、掀蓋寫字櫃（s2-secretary，靠右牆朝左）、貴妃椅（s2-chaise，靠左牆朝右）、雪茄邊几（s2-humidor）、銅鶴落地燈（s2-cranelamp）、橡膠樹（s2-plant）、銅箍字紙簍（s2-bin）、帳冊和唱片（s2-ledgers）、深綠地毯（s2-rug）、百葉窗（s2-window）、雙臂壁燈（s2-sconce）、八駿圖木雕（s2-horses）

**已退役（舊 s-，不再使用）：** 大書桌、老闆椅、客椅、閱讀椅、書櫃、成堆的書、檔案櫃、保險箱、玻璃展示櫃、象棋桌、字畫、畫軸筒、鳥籠、檯燈、盆栽、邊桌、凳子、垃圾桶、壁燈、窗戶

## storage 儲藏室
**定位：** 豪宅的收藏間，放古董、珠寶、收藏品和家族舊物，雖然有灰塵，但整齊。

**不放：** 藥櫃、冷凍櫃、清潔用品、工具這類雜物。

**已用：** 博古架（h-curio）、珠寶抽屜櫃（h-jewel）、銅鎖木箱（h-chest）、藍圖抽屜櫃（h-plan）、鐵層架和禮盒（h-shelf）、衣櫥（h-wardrobe，側放）、捲起的地毯（h-rugs）、陶甕（h-jars）、手杖筒（h-canes）、搖搖木馬（h-horse）、裝箱古董（h-crates）、樟木箱和毛毯（h-camphor）、玻璃罩建案模型（h-model）、藤籃和麻將（h-hamper）、紙箱和錄影帶（h-boxes）、靠牆的畫框和結婚照（h-frames）、蓋布太師椅（h-chair）、蓋布小桌（h-table）、壁燈（h-lamp）、蓋布油畫（h-painting）

## hall 前廳走廊
**定位：** 連接所有房間的長廊，沒有搜索點（企劃書規定道具只放四個私人房間）。家具都貼牆，每個門口旁有一件地標。

**已用：** 青花落地瓶（e-vase，三處）、半月桌和蝴蝶蘭（e-demilune）、金漆花鳥屏風（e-screen）、招財金蟾（e-toad）、盆景（e-bonsai）、百合銅花台（e-lilies）、發財樹（e-moneytree）、木雕帆船（e-ship）、開幕剪綵大合照（e-photo）、和名人握手照（e-photowall）、壁燈（e-sconce）、深綠長地毯（程式畫）

## entry 豪宅入口
**定位：** 走廊正下方的玄關，沒有搜索點。

**已用：** 鞋櫃（e-shoecab，靠左牆朝右）、衣帽架（e-coat）、郵件台（e-mail）、黃銅羅盤地板（e-medallion）、雙開大門（e-door）
