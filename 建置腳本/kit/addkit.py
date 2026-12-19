import base64,json
B=__import__('os').path.abspath(__file__).split('/建置腳本/')[0]+'/'
spec=json.load(open(B+'grandpa-art/references/spec.json',encoding='utf8'))['types']
def dim(f):
    d=open(f,'rb').read(); return int.from_bytes(d[16:20],'big'),int.from_bytes(d[20:24],'big')
P=lambda k:B+'家具生成/成品/%s.png'%k
s=open(__import__('os').path.abspath(__file__).split('/建置腳本/')[0]+'/'+'建置腳本/kit/v38_before_kitchen.html',encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
# 客廳換圖（2026-12-17 依新規則「頂面不能透視收窄」重生的三件）：底稿裡的圖換成新成品，
# 中心 x、腳底和碰撞框不變（新圖寬度不同時，左上角往內外移一半差值）。成品不存在就沿用舊圖。
import os as _os, re as _re
for _k,_new in (('lv-mahjong','lv-mahjong2'),('lv-aquarium','lv18-aqua2'),('lv-trunk','lv-trunk2')):
    if not _os.path.exists(P(_new)): continue
    _m=_re.search(r'"%s": "([A-Za-z0-9+/=]+)"'%_k,s); _ow=int.from_bytes(base64.b64decode(_m.group(1))[16:20],'big')
    rep(_m.group(0),'"%s": "%s"'%(_k,base64.b64encode(open(P(_new),'rb').read()).decode()))
    _r=_re.search(r'\["%s",(-?\d+),(-?\d+),(-?\d+),(-?\d+),(\d+),(\d+)\]'%_k,s); _nw=dim(P(_new))[0]
    _x,_f,_l,_t,_w,_h=map(int,_r.groups()); _cx=_x+_ow/2
    _hw=min(_w,_nw-4)                      # 新圖比較窄時，碰撞框跟著縮，仍以中心對齊
    rep(_r.group(0),'["%s",%d,%d,%d,%d,%d,%d]'%(_k,round(_cx-_nw/2),_f,round(_l+_w/2-_hw/2),_t,_hw,_h))
# 廚房家具（2026-12-17 整間重做 kt2-：藍本 家具生成/原圖/kt2-room.png，清單 建置腳本/kit/room_kitchen2.txt）
# 地上的家具讀 建置腳本/kit/layout2.json（id、中心 x、腳底 y、種類），用 grandpa-art/scripts/layout.py check 檢查動線
_L=json.load(open(B+'建置腳本/kit/layout2.json',encoding='utf8'))
floor=[tuple(f) for f in _L['furniture']]
# 掛牆：id、中心 x、底邊 y（相對地板上緣，負的往上）
wall=[('kt2-window2',240,-94),('kt2-shelves',404,-66),('kt2-hood',560,-122),('kt2-clock',660,-150),('kt2-rug',330,70)]
ids=sorted({f[0] for f in floor}|{w[0] for w in wall})
data={k:base64.b64encode(open(P(k),'rb').read()).decode() for k in ids}
data['kt-wall']=base64.b64encode(open(B+'牆面測試/廚房牆.png','rb').read()).decode()
data['kt-floor']=base64.b64encode(open(B+'地板測試/廚房地板.png','rb').read()).decode()
rep('const lvData={','const lvData={'+', '.join('"%s": "%s"'%kv for kv in data.items())+', ')
rep('const kitchen=room("廚房",192,1792,1024,768,"#69543b");','const kitchen=room("廚房",192,1792,16*TILE,7*TILE,"#69543b");')
rows=[]
for k,cx,feet,t in floor:
    w,h=dim(P(k)); fp=spec[t]['footprint']; fw,fh=min(fp[0],w),fp[1]
    rows.append('["%s",%d,%d,%d,%d,%d,%d]'%(k,cx-w//2,feet,cx-fw//2,feet-fh,fw,fh))
rep('const livingStart=lvLocal(480,400);','''const livingStart=lvLocal(480,400);
// ── 廚房 ──
const ktLocal=(x,y)=>({x:kitchen.x+x,y:kitchen.y+y});
const ktSprites=['''+','.join(rows)+'''].map(([id,x,feet,l,t,w,h])=>({id,x:kitchen.x+x,feet:kitchen.y+feet,hit:{...ktLocal(l,t),w,h}}));
lvSprites.push(...ktSprites);
const kitchenStart=ktLocal('''+'%d,%d'%tuple(_L['start'])+''');''')
rep(' [kitchen,["炸雞","熱茶","手工餅乾","水果","湯品"]],\n','')
rep(' ["骰子",826,262],["熱敷墊",680,66],["魚飼料",965,230],["舊懷錶",282,430],["人氣獎狀",742,384],["逗貓棒",264,356]])spots.push({name,room:living,...lvLocal(x,y)});',
 ''' ["骰子",826,262],["熱敷墊",680,66],["魚飼料",938,228],["舊懷錶",282,430],["人氣獎狀",742,384],["逗貓棒",264,356]])spots.push({name,room:living,...lvLocal(x,y)});
for(const [name,x,y] of '''+json.dumps([list(x) for x in _L['spots']],ensure_ascii=False)+''')spots.push({name,room:kitchen,...ktLocal(x,y)});''')
rep('  if(r===bedroom||r===living)continue;','  if(r===bedroom||r===living||r===kitchen)continue;')
rep('  if(s.room===living)continue;','  if(s.room===living||s.room===kitchen)continue;')
rep('architecture(ground);livingArchitecture(ground);','architecture(ground);livingArchitecture(ground);kitchenArchitecture(ground);')
wl=';'.join('g.drawImage(lvImg["%s"],x+%d-lvImg["%s"].width/2,y+(%d)-lvImg["%s"].height)'%(k,cx,k,b,k) for k,cx,b in wall)
rep('function drawBlock(g,b){','''// 廚房建築：奶油白牆＋地鐵磚、棋盤格地板；上方門通客廳、右側門通前廳、前牆兩扇窗
const ktBackDoor=area(kitchen.x+384,kitchen.y-WALL,192,WALL),ktSide=area(kitchen.x+kitchen.w,kitchen.y+128,32,192);
function ktFloor(g,b){
 const im=lvImg["kt-floor"];
 for(let y=kitchen.y-2*128;y<b.y+b.h;y+=128)for(let x=kitchen.x;x<b.x+b.w;x+=128){
  const l=Math.max(x,b.x),t=Math.max(y,b.y),w=Math.min(x+128,b.x+b.w)-l,h=Math.min(y+128,b.y+b.h)-t;
  if(w>0&&h>0)g.drawImage(im,l-x,t-y,w,h,l,t,w,h);
 }
}
function ktCaps(g){
 const {x,y,w,h}=kitchen,im=lvImg["kt-wall"];
 trim(g,x-CAP,y-WALL,WALL+h+CAP,false,im);
 for(const [top,bottom] of [[y-WALL,y+128],[y+320,y+h+CAP]]){
  g.save();g.beginPath();g.rect(x+w,top,CAP,bottom-top);g.clip();trim(g,x+w+CAP,y-WALL,WALL+h+CAP,true,im);g.restore();
 }
 box(g,area(x+w,y+126,CAP,2),"#2a1a12");box(g,area(x+w,y+320,CAP,2),"#2a1a12");
}
function ktFrontWall(g){
 const {x,y,w,h}=kitchen,front=y+h,im=lvImg["kt-wall"];
 g.save();g.beginPath();g.rect(x-CAP,front,w+2*CAP,WALL);g.clip();
 wallRow(g,x-CAP-116,x+w+CAP+128,front,0,im);g.restore();
 g.fillStyle="rgba(40,24,14,.30)";g.fillRect(x-CAP,front+CAP,w+2*CAP,5);
 g.fillStyle="rgba(40,24,14,.14)";g.fillRect(x-CAP,front+CAP+5,w+2*CAP,5);
 ktCaps(g);
}
let ktFront=null;
function ktFrontLayer(g){
 const left=kitchen.x-CAP,top=kitchen.y+kitchen.h;
 if(!ktFront){
  ktFront=document.createElement("canvas");ktFront.width=kitchen.w+2*CAP;ktFront.height=WALL;
  const c=ktFront.getContext("2d");c.imageSmoothingEnabled=false;c.translate(-left,-top);ktFrontWall(c);
 }
 g.drawImage(ktFront,left,top);
}
function kitchenArchitecture(g){
 const {x,y,w}=kitchen,back=y-WALL,im=lvImg["kt-wall"];
 ktFloor(g,kitchen);ktFloor(g,ktSide);
 wallRow(g,x,x+w,back,0,im);
 ktFloor(g,ktBackDoor);
 for(const e of [ktBackDoor.x-2,ktBackDoor.x+ktBackDoor.w])box(g,area(e,back,2,WALL),"#3a261a");
 for(const left of [x-CAP,x+w])g.drawImage(im,0,0,CAP,CAP,left,back,CAP,CAP);
 ktCaps(g);
 '''+wl+''';
 ktFrontWall(g);
}
function drawBlock(g,b){''')
rep(' const shown=!editor.active&&currentRoom()===living?living:bedroom;',' const cr=currentRoom(),shown=!editor.active&&(cr===living||cr===kitchen)?cr:bedroom;')
rep(' layers.push([living.y+living.h+WALL-1,()=>lvFrontLayer(ctx)]);',' layers.push([living.y+living.h+WALL-1,()=>lvFrontLayer(ctx)],[kitchen.y+kitchen.h+WALL-1,()=>ktFrontLayer(ctx)]);')
rep('if(currentRoom()!==living)Object.assign','if(currentRoom()!==living&&currentRoom()!==kitchen)Object.assign')
rep('for(const [id,at] of [["go-living",livingStart],','for(const [id,at] of [["go-living",livingStart],["go-kitchen",kitchenStart],')
rep('<button id="go-living">到客廳</button>','<button id="go-living">到客廳</button><button id="go-kitchen">到廚房</button>')
rep('const walkable=[...rooms,...passages];','const walkable=[...rooms,...passages];\n// 前牆後面還有一段地板：主角可以走進去，被前牆擋住下半身\nconst BEHIND=80;\nwalkable.push(...[bedroom,living,kitchen].map(r=>area(r.x,r.y+r.h,r.w,BEHIND)));')
rep('const currentRoom=()=>rooms.find(r=>contains(r,state.player.x,state.player.y));','const currentRoom=()=>rooms.find(r=>contains(r,state.player.x,state.player.y)||[bedroom,living,kitchen].includes(r)&&contains(area(r.x,r.y+r.h,r.w,BEHIND),state.player.x,state.player.y));')
# ── 客廳整間重做（2026-12-17，lv2-；藍本 家具生成/原圖/lv2-room.png，清單 建置腳本/liv/batch2.txt）──
# 地上的家具和搜索點讀 建置腳本/liv/layout2.json；掛牆的在下面 _lvwall（id、中心 x、底邊 y，負的往上）；地毯 _lvrug（中心 x、中心 y）。
# 任何一件成品還沒有時，整個客廳沿用舊底稿。
_LV=json.load(open(B+'建置腳本/liv/layout2.json',encoding='utf8'))
_lvwall=[('lv2-window',265,-50),('lv2-window',775,-50),('lv2-sconce',370,-120),('lv2-sconce',668,-120),('lv2-painting-s',519,-112),('lv2-award',862,-112)]
_lvrug=('lv2-rug',522,196)
_lvids=sorted({f[0] for f in _LV['furniture']}|{w[0] for w in _lvwall}|{_lvrug[0]})
if all(_os.path.exists(P(k)) for k in _lvids):
    rep('const lvData={','const lvData={'+', '.join('"%s": "%s"'%(k,base64.b64encode(open(P(k),'rb').read()).decode()) for k in _lvids)+', ')
    _rows=[]
    for k,cx,feet,t in _LV['furniture']:
        w,h=dim(P(k)); fp=spec[t]['footprint']; fw,fh=min(fp[0],w),fp[1]
        _rows.append('["%s",%d,%d,%d,%d,%d,%d]'%(k,cx-w//2,feet,cx-fw//2,feet-fh,fw,fh))
    _m=_re.search(r'const lvSprites=\[\n.*?\n\]\.map',s,_re.S)
    rep(_m.group(0),'const lvSprites=[\n '+','.join(_rows)+'\n].map')
    _m=_re.search(r' g\.drawImage\(lvImg\.painting,x\+432,back\+40\);\n g\.drawImage\(lvImg\["lv-window"\].*?\n',s)
    rep(_m.group(0),' '+';'.join('g.drawImage(lvImg["%s"],x+%d-lvImg["%s"].width/2,y+(%d)-lvImg["%s"].height)'%(k,cx,k,b,k) for k,cx,b in _lvwall)+';\n')
    rep('g.drawImage(lvImg.rug,x+502-Math.floor(lvImg.rug.width/2),y+224-Math.floor(lvImg.rug.height/2));',
        'g.drawImage(lvImg["%s"],x+%d-Math.floor(lvImg["%s"].width/2),y+%d-Math.floor(lvImg["%s"].height/2));'%(_lvrug[0],_lvrug[1],_lvrug[0],_lvrug[2],_lvrug[0]))
    _m=_re.search(r'for\(const \[name,x,y\] of \[\["收藏公仔".*?\]\]\)spots\.push\(\{name,room:living',s,_re.S)
    rep(_m.group(0),'for(const [name,x,y] of '+json.dumps(_LV['spots'],ensure_ascii=False)+')spots.push({name,room:living')
    _m=_re.search(r'const livingStart=lvLocal\(\d+,\d+\);',s)
    rep(_m.group(0),'const livingStart=lvLocal(%d,%d);'%tuple(_LV['start']))
exec(open(__import__('os').path.abspath(__file__).split('/建置腳本/')[0]+'/'+'建置腳本/study/addstudy.py',encoding='utf8').read())
# 主角走到前牆後面時，主角和影子都只畫到前牆牆頂下緣，腳和影子不露在下面那面牆上
rep('  ctx.fillStyle="#0000004d";ctx.beginPath();ctx.ellipse(x,y,22,8,0,0,Math.PI*2);ctx.fill();\n  ctx.drawImage(im,x-heroPivot[d]',
    '  const fr=passages.some(p=>x>=p.x&&x<p.x+p.w&&y>=p.y-8&&y<p.y+p.h)?null:rooms.find(r=>x>=r.x&&x<r.x+r.w&&y>=r.y+r.h-8&&y<r.y+r.h+BEHIND+8);\n'
    '  ctx.save();if(fr){ctx.beginPath();ctx.rect(x-90,y-260,180,fr.y+fr.h+CAP-(y-260));ctx.clip();}\n'
    '  ctx.fillStyle="#0000004d";ctx.beginPath();ctx.ellipse(x,y,22,8,0,0,Math.PI*2);ctx.fill();\n  ctx.drawImage(im,x-heroPivot[d],y-im.height);ctx.restore();return;\n  ctx.drawImage(im,x-heroPivot[d]')
exec(open(B+'建置腳本/kit/addfull.py',encoding='utf8').read())
exec(open(B+'建置腳本/kit/addjump.py',encoding='utf8').read())
rep('<title>爺爺還沒死｜客廳 Demo v38</title>','<title>爺爺還沒死｜豪宅 Demo</title>')
rep('<p>豪宅動線 Demo v38 · 客廳試擺</p>','<p>豪宅動線 Demo</p>')
# 角色走路速度（px/秒），原本 282；2026-12-19 使用者要求走快一點。走路動畫照移動距離換格，會跟著變快
rep('s=282*dt/Math.hypot(dx,dy)','s=380*dt/Math.hypot(dx,dy)')
exec(open(B+'建置腳本/bed/addbedplant.py',encoding='utf8').read())
exec(open(B+'建置腳本/search/addsearch.py',encoding='utf8').read())
exec(open(B+'建置腳本/search/addheld.py',encoding='utf8').read())
exec(open(B+'建置腳本/map/addspread.py',encoding='utf8').read())
exec(open(B+'建置腳本/ui/addui.py',encoding='utf8').read())
open(B+'grandpa-mansion-demo.html','w',encoding='utf8').write(s); print('ok')
