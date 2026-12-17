# 由 addkit.py 在寫檔前最後 exec：s、rep 都已存在
# 客廳往左、書房往右各移 SHIFT，離病房遠一點（2026-12-17：先 256，再加到 512）。
# 前廳走廊往兩邊加長接住兩扇門；走廊擺設的位置在 hall/addhall.py（照加長後的走廊排）。
# 客廳往左會超出地圖，所以整張地圖往右挪 OX、地圖寬度加 2*SHIFT-... 讓兩邊都放得下。
SHIFT=512
OX=SHIFT-256          # 客廳原本 x=352，左邊最多只能再移 256（留牆頂和邊）
for name,x in (('爺爺病房',1440),('前廳走廊',704),('客廳',352),('廚房',352),('書房',2272),('儲藏室',2272),('豪宅入口',1632)):
    nx=x+OX
    if name=='客廳': nx=x-SHIFT+OX
    if name=='書房': nx=x+SHIFT+OX
    if name=='前廳走廊': nx=x-SHIFT+OX
    rep('room("%s",%d,'%(name,x),'room("%s",%d,'%(name,nx))
rep('const hall=room("前廳走廊",%d,1568,2144,256,'%(704-SHIFT+OX),'const hall=room("前廳走廊",%d,1568,%d,256,'%(704-SHIFT+OX,2144+2*SHIFT))
rep('WORLD_W=3648,','WORLD_W=%d,'%(3648+OX+SHIFT))
rep('const f=.053,ox=14,oy=8;','const f=%.4f,ox=14,oy=8;'%(.053*3648/(3648+OX+SHIFT)))
