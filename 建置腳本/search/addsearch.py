# 由 addkit.py 在 addspread 之前 exec：s、rep、B 都已存在
# 搜索後的家具圖（2026-12-19 使用者要求）：搜過的搜索點，對應家具換成「打開、物品浮起」的版本（<id>-s）。
# 換上的是 <id>-open：原圖只替換打開的那一塊（patch.py＋boxes.json），搜索前後家具不會像在移動。
# 2026-12-19 每間房增加到 10 個搜索點（道具取自企劃書道具池）；遊戲之後每天隨機挑 5 個，demo 先全部列出。
# 搜索後只畫打開的狀態，不畫拿到的物品（2026-12-19 使用者要求）；norm.py 重跑後要再跑 strip.py 拿掉浮起的物品。
# 搜索點不放按摩椅：暖暖包改放魚缸下的櫃子。
# 對講機改放水槽下的櫃子（牆上對講機掛在門口像浮在半空，已拿掉）；鮮魚湯改放冰箱（餐桌搜索後的樣子很怪，餐桌不放搜索點）。
import base64, os
SW={'麻油雞':'lv2-coffee','偷喝雞湯的照片':'lv2-console','遺囑範本':'lv2-bench','暖暖包':'lv2-aquarium','威而鋼':'lv2-gifts',
    '加了瀉藥的湯':'kt2-stove','空紅包':'kt2-hutch','鮮魚湯':'kt2-fridge','偷改的願望清單':'kt2-baskets','對講機':'kt2-sink',
    '黑膠唱片':'lv2-piano','舊皮夾':'lv2-sofa','黏在椅子上的膠':'lv2-armchair','老花眼鏡':'lv2-sidetable','灌了鉛的骰子':'lv2-mahjong',
    '鮑魚罐頭':'kt2-island','米缸現金':'kt2-crocks','陳年普洱茶':'kt2-watertable','過期營養品':'kt2-bin','茶具組':'kt2-trolley'}
F=lambda k:B+'家具生成/成品/%s.png'%k
ok={n:k for n,k in SW.items() if os.path.exists(F(k+'-open')) and os.path.exists(F(k))}
ids=set(ok.values())|{k+'-open' for k in ok.values()}
rep('const lvData={','const lvData={'+''.join('"%s": "%s", '%(k,base64.b64encode(open(F(k),'rb').read()).decode()) for k in sorted(ids)))
add=''
if 'kt2-intercom' in ok.values():   # 廚房右側門邊的牆上，底部離地板 70px
    add+='lvSprites.push({id:"kt2-intercom",x:kitchen.x+930-24,feet:kitchen.y-76,hit:{x:0,y:0,w:0,h:0}});\n'
add+='for(const [n,id] of %s){const f=lvSprites.find(f=>f.id===id);if(f){f.spot=n;f.alt=id+"-open"}}\n'%json.dumps([[n,k] for n,k in ok.items()],ensure_ascii=False)
rep('const storageStart=',add+'const storageStart=')
rep('for(const f of lvSprites)layers.push([f.feet,()=>{const im=lvImg[f.id];ctx.drawImage(im,f.x,f.feet+PAD-im.height);}])',
    'for(const f of lvSprites)layers.push([f.feet,()=>{const s=f.alt&&[...state.found].some(t=>t.name===f.spot);const im=lvImg[s?f.alt:f.id];ctx.drawImage(im,f.x+Math.round((lvImg[f.id].width-im.width)/2),f.feet+PAD-im.height);}])')
