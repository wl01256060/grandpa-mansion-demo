# 四間房（客廳、書房、廚房、儲藏室）的門縮成 2 格寬（128px，原本 3 格置中縮），門口加門框（家具生成/成品/door-frame.png，172×200，開口正好 128）
data={'door-frame':base64.b64encode(open(P('door-frame'),'rb').read()).decode()}
rep('const lvData={','const lvData={'+', '.join('"%s": "%s"'%kv for kv in data.items())+', ')
# 客廳、書房：門在房間前牆（＝走廊後牆）
rep('area(living.x+384,living.y+living.h,192,WALL)','area(living.x+416,living.y+living.h,128,WALL)',2)
rep('area(study.x+320,study.y+study.h,192,WALL)','area(study.x+352,study.y+study.h,128,WALL)',2)
# 廚房、儲藏室：門在房間後牆，通道從走廊前牆穿過
rep('ktBackDoor=area(kitchen.x+832,kitchen.y-WALL,192,WALL)','ktBackDoor=area(kitchen.x+864,kitchen.y-WALL,128,WALL)')
rep('area(kitchen.x+832,hall.y+hall.h,192,','area(kitchen.x+864,hall.y+hall.h,128,')
rep('const sgBackDoor=area(storage.x,storage.y-WALL,192,WALL);','const sgBackDoor=area(storage.x+32,storage.y-WALL,128,WALL);')
rep('area(storage.x,hall.y+hall.h,192,','area(storage.x+32,hall.y+hall.h,128,')
# 門框：底對齊地面、置中對門。都畫在地面層（客廳、書房的門框在走廊後牆上；前牆圖層只畫牆頂，畫在那裡會被切掉）
rep('''function hallArchitecture(g){''','''function doorFrame(g,d,bottom){const im=lvImg["door-frame"];g.drawImage(im,d.x+d.w/2-im.width/2,bottom-im.height);}
function hallArchitecture(g){''')
rep(''' g.drawImage(dr,entry.x+192-dr.width/2,entry.y+entry.h+CAP-dr.height);
}''',''' g.drawImage(dr,entry.x+192-dr.width/2,entry.y+entry.h+CAP-dr.height);
 doorFrame(g,ktBackDoor,kitchen.y);doorFrame(g,sgBackDoor,storage.y);doorFrame(g,lvDoor,hall.y);doorFrame(g,stDoor,hall.y);
}''')
# ── 門上方的牆不要有接縫 ──
# 牆畫成一整條連續的（不在門的位置斷開），地板只補在門框橫楣以下；角色前面那塊直接從畫好的地面和前牆圖層複製，像素和旁邊完全一樣
FR=20  # 門框圖最上面 14 列只有中間的雕花，20 列以下橫楣才整條實心；地板從這裡往下補
# 走廊前牆：廚房、儲藏室的門口不再挖開（只剩入口）
rep('const hlBottomGaps=[[kitchen.x+832,kitchen.x+1024],[entry.x,entry.x+entry.w],[storage.x,storage.x+192]];','const hlBottomGaps=[[entry.x,entry.x+entry.w]];')
# 走廊後牆：整條連續，病房門整個挖空，客廳、書房門只補橫楣以下的地板
rep(""" let cur=x-CAP;
 for(const d of [...hlTopDoors].sort((p,q)=>p.x-q.x)){if(d.x>cur)wallRow(g,cur,d.x,back,0,im);cur=d.x+d.w;}
 wallRow(g,cur,x+w+CAP,back,0,im);
 for(const d of hlTopDoors){box(g,area(d.x-4,back+CAP,4,WALL-CAP),"#2a1a12");box(g,area(d.x+d.w,back+CAP,4,WALL-CAP),"#2a1a12");}""",""" wallRow(g,x-CAP,x+w+CAP,back,0,im);
 parquet(g,bedroomDoor);
 for(const e of [bedroomDoor.x-4,bedroomDoor.x+bedroomDoor.w])box(g,area(e,back+CAP,4,WALL-CAP),"#2a1a12");
 const fh=lvImg["door-frame"].height-%d;
 lvFloor(g,area(lvDoor.x,y-fh,lvDoor.w,fh));stFloor(g,area(stDoor.x,y-fh,stDoor.w,fh));
 // 廚房、儲藏室門口：走廊前牆牆頂和房間後牆之間那幾列，用旁邊的顏色補起來
 for(const [d,r] of [[ktBackDoor,kitchen],[sgBackDoor,storage]]){const t=front+CAP,b=r.y-WALL;if(b>t)g.drawImage(g.canvas,d.x+d.w+40,t,1,b-t,d.x,t,d.w,b-t);}"""%FR)
# 廚房、儲藏室後牆：地板只補橫楣以下，不畫門邊深色線（門框蓋住）
rep(""" ktFloor(g,ktBackDoor);
 for(const e of [ktBackDoor.x-2,ktBackDoor.x+ktBackDoor.w])box(g,area(e,back,2,WALL),"#3a261a");""",""" {const fh=lvImg["door-frame"].height-%d;ktFloor(g,area(ktBackDoor.x,y-fh,ktBackDoor.w,fh));}"""%FR)
rep(""" sgFloor(g,sgBackDoor);
 box(g,area(sgBackDoor.x+sgBackDoor.w,back,2,WALL),"#3a261a");""",""" {const fh=lvImg["door-frame"].height-%d;sgFloor(g,area(sgBackDoor.x,y-fh,sgBackDoor.w,fh));}"""%FR)
# 客廳、書房前牆（牆頂）：整條連續，不在門的位置斷開
rep('for(const [left,right] of [[x-CAP,lvDoor.x],[lvDoor.x+lvDoor.w,x+w+CAP]]){','for(const [left,right] of [[x-CAP,x+w+CAP]]){')
rep('\n trim(g,lvDoor.x,front,CAP,true,lvImg.wall);trim(g,lvDoor.x+lvDoor.w,front,CAP,false,lvImg.wall);','')
rep('for(const [left,right] of [[x-CAP,stDoor.x],[stDoor.x+stDoor.w,x+w+CAP]]){','for(const [left,right] of [[x-CAP,x+w+CAP]]){')
rep('\n trim(g,stDoor.x,front,CAP,true,im);trim(g,stDoor.x+stDoor.w,front,CAP,false,im);','')
# 角色前面的門頂：從地面（已畫好連續牆和門框）＋前牆圖層直接複製
rep(""" doorFrame(g,ktBackDoor,kitchen.y);doorFrame(g,sgBackDoor,storage.y);doorFrame(g,lvDoor,hall.y);doorFrame(g,stDoor,hall.y);
}""",""" doorFrame(g,ktBackDoor,kitchen.y);doorFrame(g,sgBackDoor,storage.y);doorFrame(g,lvDoor,hall.y);doorFrame(g,stDoor,hall.y);
 buildDoorTops(g);
}
const doorTops=[];
function buildDoorTops(g){
 const fr=lvImg["door-frame"],HEAD=40;
 for(const [d,bottom,top,layer] of [[lvDoor,hall.y,hall.y-WALL,lvFrontLayer],[stDoor,hall.y,hall.y-WALL,stFrontLayer],[ktBackDoor,kitchen.y,hall.y+hall.h,null],[sgBackDoor,storage.y,hall.y+hall.h,null]]){
  const ox=d.x+d.w/2-fr.width/2,c=document.createElement("canvas");
  c.width=fr.width;c.height=bottom-fr.height+HEAD-top;
  const k=c.getContext("2d");k.imageSmoothingEnabled=false;k.translate(-ox,-top);
  k.drawImage(g.canvas,0,0);if(layer)layer(k);
  doorTops.push({c,x:ox,y:top,key:bottom});
 }
}""")
rep(' layers.push([bedroom.y+bedroom.h+BEHIND,()=>frontWallLayer(ctx)],',
    ' for(const t of doorTops)layers.push([t.key,()=>ctx.drawImage(t.c,t.x,t.y)]);\n layers.push([bedroom.y+bedroom.h+BEHIND,()=>frontWallLayer(ctx)],')
# 牆頂不用金色：所有牆頂、側牆、轉角改用 牆面測試/牆頂.png（走廊牆最上面 24 列，金色和銅色線改成胡桃木色）
rep('const lvData={','const lvData={"wall-cap": "%s", '%base64.b64encode(open(B+'牆面測試/牆頂.png','rb').read()).decode())
rep('lvImg["hl-wall"],0,0,','lvImg["wall-cap"],0,0,',7)
# ── 病房門：3 格寬（192，原本 4 格 256，置中縮），用 3 格門框 door-frame3（236×200，開口 192）──
rep('const lvData={','const lvData={"door-frame3": "%s", '%base64.b64encode(open(P('door-frame3'),'rb').read()).decode())
rep('bedroomDoor=area(bedroom.x+4*TILE,bedroom.y+bedroom.h,4*TILE,WALL);','bedroomDoor=area(bedroom.x+4*TILE+32,bedroom.y+bedroom.h,3*TILE,WALL);')
# 病房前牆（牆頂）整條連續
rep('for(const [left,right] of [[x-CAP,doorStart],[doorEnd,x+w+CAP]]){','for(const [left,right] of [[x-CAP,x+w+CAP]]){')
rep('\n trim(g,doorStart,front,CAP,true);trim(g,doorEnd,front,CAP,false);','')
# 走廊後牆：病房門也只補橫楣以下的地板
rep(''' parquet(g,bedroomDoor);
 for(const e of [bedroomDoor.x-4,bedroomDoor.x+bedroomDoor.w])box(g,area(e,back+CAP,4,WALL-CAP),"#2a1a12");
 const fh=lvImg["door-frame"].height-%d;'''%FR,''' const fh=lvImg["door-frame"].height-%d;
 parquet(g,area(bedroomDoor.x,y-fh,bedroomDoor.w,fh));'''%FR)
rep('function doorFrame(g,d,bottom){const im=lvImg["door-frame"];','function doorFrame(g,d,bottom,im=lvImg["door-frame"]){')
rep('doorFrame(g,stDoor,hall.y);\n buildDoorTops(g);','doorFrame(g,stDoor,hall.y);doorFrame(g,bedroomDoor,hall.y,lvImg["door-frame3"]);\n buildDoorTops(g);')
rep(''' const fr=lvImg["door-frame"],HEAD=40;
 for(const [d,bottom,top,layer] of [''',''' const HEAD=40;
 for(const [d,bottom,top,layer,fr=lvImg["door-frame"]] of [[bedroomDoor,hall.y,hall.y-WALL,frontWallLayer,lvImg["door-frame3"]],''')
# ── 牆頂交接 ──
# 1. 廚房、儲藏室上移 32，後牆牆頂和走廊前牆牆頂重疊成同一條
rep('const kitchen=room("廚房",352,2080,','const kitchen=room("廚房",352,2048,')
rep('const storage=room("儲藏室",2272,2080,','const storage=room("儲藏室",2272,2048,')
# 2. 牆頂紋理對齊世界座標（不同段的牆頂接在一起不會錯位）
rep('for(let x=left;x<right;x+=128){const w=Math.min(128,right-x);g.drawImage(lvImg["wall-cap"],0,0,w,CAP,x,y,w,CAP);}','capRow(g,left,right,y);')
rep('function wallRow(g,left,right,y,shift=0,art=wallArt){','''function capRow(g,l,r,y){for(let x=Math.floor(l/128)*128;x<r;x+=128){const a=Math.max(x,l),b=Math.min(x+128,r);if(b>a)g.drawImage(lvImg["wall-cap"],a-x,0,b-a,CAP,a,y,b-a,CAP);}}
function wallRow(g,left,right,y,shift=0,art=wallArt){''')
# 3. 入口側牆：頂端不斜切（從走廊前牆牆頂下方直直接上），內角再用走廊牆頂斜切蓋上
rep(' trim(g,entry.x-CAP,front,entry.y+entry.h-front+CAP,false,im);trim(g,entry.x+entry.w+CAP,front,entry.y+entry.h-front+CAP,true,im);',
    ' g.save();g.beginPath();g.rect(entry.x-CAP-1,front,entry.w+2*CAP+2,entry.y+entry.h-front+CAP+1);g.clip();\n trim(g,entry.x-CAP,front-CAP,entry.y+entry.h-front+2*CAP,false,im);trim(g,entry.x+entry.w+CAP,front-CAP,entry.y+entry.h-front+2*CAP,true,im);g.restore();')
# 4. T 字接頭：走廊前牆（＝廚房、儲藏室後牆）牆頂整條重畫在最上面，所有側牆停在它下緣；入口兩個內角斜切
rep(' buildDoorTops(g);\n}',''' {const L=x-CAP,R=x+w+CAP,a=entry.x,b=entry.x+entry.w;
  g.save();g.beginPath();
  g.moveTo(L,front);g.lineTo(a,front);g.lineTo(a-CAP,front+CAP);g.lineTo(L,front+CAP);g.closePath();
  g.moveTo(b,front);g.lineTo(R,front);g.lineTo(R,front+CAP);g.lineTo(b+CAP,front+CAP);g.closePath();
  g.clip();capRow(g,L,R,front);g.restore();}
 // 走廊後牆（＝病房、客廳、書房前牆）牆頂：地面上先畫一次，角色前面再用 backCapLayer 畫一次
 capRow(g,x-CAP,x+w+CAP,back);
 buildDoorTops(g);
}
let backCap=null;
function backCapLayer(g){
 if(!backCap){backCap=document.createElement("canvas");backCap.width=hall.w+2*CAP;backCap.height=CAP;
  const k=backCap.getContext("2d");k.imageSmoothingEnabled=false;k.translate(-(hall.x-CAP),-(hall.y-WALL));capRow(k,hall.x-CAP,hall.x+hall.w+CAP,hall.y-WALL);}
 g.drawImage(backCap,hall.x-CAP,hall.y-WALL);
}''')
rep('k.drawImage(g.canvas,0,0);if(layer)layer(k);','k.drawImage(g.canvas,0,0);if(layer){layer(k);backCapLayer(k);}')
rep('[storage.y+storage.h+BEHIND,()=>sgFrontLayer(ctx)]);','[storage.y+storage.h+BEHIND,()=>sgFrontLayer(ctx)]);\n layers.push([hall.y-WALL+BEHIND+0.5,()=>backCapLayer(ctx)]);')
# 5. 側牆從牆頂下方接出來的 T 字：牆頂最下面 3 列是淺色（壁紙色），把側牆往上延伸蓋過這 3 列，才會接在一起
rep(' capRow(g,x-CAP,x+w+CAP,back);\n buildDoorTops(g);',''' capRow(g,x-CAP,x+w+CAP,back);
 for(const [tx,ty] of hlTJoins())g.drawImage(g.canvas,tx,ty,CAP,3,tx,ty-3,CAP,3);
 buildDoorTops(g);''')
rep('function backCapLayer(g){','''// 側牆頂端在牆頂下緣的位置：[x, 牆頂下緣 y]
function hlTJoins(){const b=hall.y-WALL+CAP,f=hall.y+hall.h+CAP;
 return [[hall.x-CAP,b],[hall.x+hall.w,b],[kitchen.x+kitchen.w,f],[storage.x-CAP,f]];}
function backCapLayer(g){''')
rep('capRow(k,hall.x-CAP,hall.x+hall.w+CAP,hall.y-WALL);}','capRow(k,hall.x-CAP,hall.x+hall.w+CAP,hall.y-WALL);\n  for(const [tx,ty] of hlTJoins().slice(0,2))k.drawImage(world,tx,ty,CAP,3,tx,ty-3,CAP,3);}')
# 6. 入口大門拿掉（圖和碰撞都不要），入口前牆只剩牆頂
rep(' g.drawImage(dr,entry.x+192-dr.width/2,entry.y+entry.h+CAP-dr.height);\n','\n')
rep(',area(entry.x+107,entry.y+entry.h+24-120,170,96)];','];')
# 7. 拿掉「到客廳／到廚房／到書房／到儲藏室／到病房」和「編輯家具」按鈕（程式裡用到的地方先檢查按鈕在不在）
rep('<button id="go-living">到客廳</button><button id="go-kitchen">到廚房</button><button id="go-study">到書房</button><button id="go-storage">到儲藏室</button><button id="go-bedroom">到病房</button>','')
rep('<button id="furniture-edit" aria-pressed="false">編輯家具</button>','')
rep('["go-bedroom",bedroomStart]])$(id).onclick=','["go-bedroom",bedroomStart]])if($(id))$(id).onclick=')
rep('$("furniture-edit").onclick=()=>toggleEditor(!editor.active);','')
rep(' button("furniture-edit",active);\n $("furniture-edit").textContent=active?"完成編輯":"編輯家具";',' if($("furniture-edit")){button("furniture-edit",active);$("furniture-edit").textContent=active?"完成編輯":"編輯家具";}')
