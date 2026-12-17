# 前廳走廊與豪宅入口：暖灰褐花紋壁紙＋胡桃護牆板、灰米大理石地板、深綠長地毯、黃銅羅盤
# 走廊座標：hall 左上為 (0,0)；入口座標：entry 左上為 (0,0)。（家具：id、中心 x、腳底 y、種類）
# 2026-12-17 走廊加長成 3168（map/addspread.py SHIFT=512）後重排；門的位置（走廊座標）：
#   後牆：客廳 64–192、病房 1504–1760、書房 2944–3072；前牆：廚房 992–1184、入口 1440–1824、儲藏室 2080–2272
hall_floor=[('e-vase',290,52,'e_vase'),('e2-console',520,50,'e2_console'),('e2-cloisonne',760,54,'e2_cloisonne'),('e-screen',1010,46,'e_screen'),
 ('e2-jade',1240,52,'e2_jade'),('e-toad',1420,56,'e_toad'),
 ('e2-lacquer',1900,50,'e2_lacquer'),('e2-ding',2160,56,'e2_ding'),('e2-bench',2420,48,'e2_bench'),('e-demilune',2720,50,'e_demilune'),
 ('e-bonsai',220,244,'e_bonsai'),('e-lilies',560,240,'e_lilies'),('e2-lotus',860,246,'e2_lotus'),('e2-bamboo',1310,240,'e2_bamboo'),
 ('e-moneytree',1950,246,'e_moneytree'),('e-ship',2560,238,'e_ship')]
# 每件只放一次（2026-12-17 使用者要求走廊不重複擺放）
hall_wall=[('e2-lantern',380,-120),('e2-crane',520,-96),('e-photo',1900,-90),('e2-mirror',2160,-96),('e-sconce',2420,-120),('e-photowall',2720,-90)]
entry_floor=[('e-shoecab',36,200,'e_shoecab'),('e-coat',345,110,'e_coat'),('e-mail',350,236,'e_mail')]
ids=sorted({f[0] for f in hall_floor+entry_floor}|{w[0] for w in hall_wall}|{'e-door','e-medallion'})
data={k:base64.b64encode(open(P(k),'rb').read()).decode() for k in ids}
data['hl-wall']=base64.b64encode(open(B+'牆面測試/走廊牆.png','rb').read()).decode()
data['hl-floor']=base64.b64encode(open(B+'地板測試/走廊地板.png','rb').read()).decode()
rep('const lvData={','const lvData={'+', '.join('"%s": "%s"'%kv for kv in data.items())+', ')
def rows(fl):
    out=[]
    for k,cx,feet,t in fl:
        w,h=dim(P(k)); fp=spec[t]['footprint']; fw,fh=min(fp[0],w),fp[1]
        out.append('["%s",%d,%d,%d,%d,%d,%d]'%(k,cx-w//2,feet,cx-fw//2,feet-fh,fw,fh))
    return ','.join(out)
dw,dh=dim(P('e-door'))
wl=';'.join('g.drawImage(lvImg["%s"],x+%d-lvImg["%s"].width/2,y+(%d)-lvImg["%s"].height)'%(k,cx,k,b,k) for k,cx,b in hall_wall)
rep('const storageStart=sgLocal(620,320);','''const storageStart=sgLocal(620,320);
// ── 前廳走廊、豪宅入口 ──
const hlLocal=(x,y)=>({x:hall.x+x,y:hall.y+y}),enLocal=(x,y)=>({x:entry.x+x,y:entry.y+y});
lvSprites.push(...['''+rows(hall_floor)+'''].map(([id,x,feet,l,t,w,h])=>({id,x:hall.x+x,feet:hall.y+feet,hit:{...hlLocal(l,t),w,h}})));
lvSprites.push(...['''+rows(entry_floor)+'''].map(([id,x,feet,l,t,w,h])=>({id,x:entry.x+x,feet:entry.y+feet,hit:{...enLocal(l,t),w,h}})));
''')
# 大門：整扇門都不能走（門高 dh，底端在前牆牆頂下緣）
rep('area(lawyer.x-22,lawyer.y-24,44,30)];','area(lawyer.x-22,lawyer.y-24,44,30),area(entry.x+%d,entry.y+entry.h+24-%d,%d,%d)];'%(192-dw//2,dh,dw,dh-24))
# 牆頂統一：所有房間的牆頂（側牆、前牆、後牆最上面一條、轉角）都用走廊牆的牆頂
import re as _re
rep('for(let u=0;u<len;u+=128)g.drawImage(art,0,0,Math.min(128,len-u),CAP,u,0,Math.min(128,len-u),CAP);',
    'for(let u=0;u<len;u+=128)g.drawImage(lvImg["hl-wall"],0,0,Math.min(128,len-u),CAP,u,0,Math.min(128,len-u),CAP);')
rep(' strip(0,WALL,0);\n if(shift)strip(PAPER_TOP,PAPER_BOTTOM,shift);\n}',
    ' strip(0,WALL,0);\n if(shift)strip(PAPER_TOP,PAPER_BOTTOM,shift);\n for(let x=left;x<right;x+=128){const w=Math.min(128,right-x);g.drawImage(lvImg["hl-wall"],0,0,w,CAP,x,y,w,CAP);}\n}')
s,n=_re.subn(r'g\.drawImage\((wallArt|lvImg\.wall|lvImg\["[a-z-]+"\]|im),0,0,CAP,CAP,',r'g.drawImage(lvImg["hl-wall"],0,0,CAP,CAP,',s); print('corners',n)
rep('// 前牆只畫牆頂飾條（CAP），下方立面不畫','''// 走廊與入口建築
const hlTopDoors=[bedroomDoor,lvDoor,stDoor];
const hlBottomGaps=[[kitchen.x+832,kitchen.x+1024],[entry.x,entry.x+entry.w],[storage.x,storage.x+192]];
function hlFloor(g,b){
 const im=lvImg["hl-floor"];
 for(let y=hall.y-4*128;y<b.y+b.h;y+=128)for(let x=hall.x-128*6;x<b.x+b.w;x+=128){
  const l=Math.max(x,b.x),t=Math.max(y,b.y),w=Math.min(x+128,b.x+b.w)-l,h=Math.min(y+128,b.y+b.h)-t;
  if(w>0&&h>0)g.drawImage(im,l-x,t-y,w,h,l,t,w,h);
 }
}
function hlRunner(g){
 const x=hall.x+120,y=hall.y+105,w=hall.w-240,h=90;
 box(g,area(x,y,w,h),"#2a2018");box(g,area(x+2,y+2,w-4,h-4),"#b8934a");box(g,area(x+6,y+6,w-12,h-12),"#2f463a");box(g,area(x+9,y+9,w-18,h-18),"#3f5a4a");
 g.fillStyle="#b8934a";
 for(let cx=x+48;cx<x+w-30;cx+=96){g.beginPath();g.moveTo(cx,y+h/2-11);g.lineTo(cx+11,y+h/2);g.lineTo(cx,y+h/2+11);g.lineTo(cx-11,y+h/2);g.closePath();g.fill();}
 g.fillStyle="rgba(255,240,200,.10)";g.fillRect(x+9,y+9,w-18,4);
}
function hallArchitecture(g){
 const {x,y,w,h}=hall,back=y-WALL,front=y+h,im=lvImg["hl-wall"];
 hlFloor(g,hall);hlFloor(g,area(entry.x,front,entry.w,entry.y+entry.h-front));
 for(const [a,b] of hlBottomGaps)if(a!==entry.x)hlFloor(g,area(a,front,b-a,32));
 // 後牆：門的位置挖空，門框兩側加深色邊
 let cur=x-CAP;
 for(const d of [...hlTopDoors].sort((p,q)=>p.x-q.x)){if(d.x>cur)wallRow(g,cur,d.x,back,0,im);cur=d.x+d.w;}
 wallRow(g,cur,x+w+CAP,back,0,im);
 for(const d of hlTopDoors){box(g,area(d.x-4,back+CAP,4,WALL-CAP),"#2a1a12");box(g,area(d.x+d.w,back+CAP,4,WALL-CAP),"#2a1a12");}
 hlRunner(g);
 '''+wl+''';
 // 入口地板的黃銅羅盤、大門
 const md=lvImg["e-medallion"];g.drawImage(md,entry.x+192-md.width/2,entry.y+90-md.height);
 const dr=lvImg["e-door"];
 // 走廊前牆、兩端側牆、入口側牆與前牆（只畫牆頂）
 g.save();g.beginPath();
 let c=x-CAP;for(const [a,b] of hlBottomGaps){g.rect(c,front,a-c,CAP);c=b;}g.rect(c,front,x+w+CAP-c,CAP);
 g.rect(entry.x-CAP,entry.y+entry.h,entry.w+2*CAP,CAP);g.clip();
 wallRow(g,x-CAP-116,x+w+CAP+128,front,0,im);wallRow(g,entry.x-CAP-116,entry.x+entry.w+CAP+128,entry.y+entry.h,0,im);g.restore();
 trim(g,x-CAP,back,WALL+h+CAP,false,im);trim(g,x+w+CAP,back,WALL+h+CAP,true,im);
 trim(g,entry.x-CAP,front,entry.y+entry.h-front+CAP,false,im);trim(g,entry.x+entry.w+CAP,front,entry.y+entry.h-front+CAP,true,im);
 g.drawImage(dr,entry.x+192-dr.width/2,entry.y+entry.h+CAP-dr.height);
}
// 前牆只畫牆頂飾條（CAP），下方立面不畫''')
rep('if(r===bedroom||r===living||r===kitchen||r===study||r===storage)continue;','if(r===bedroom||r===living||r===kitchen||r===study||r===storage||r===hall||r===entry)continue;')
rep('studyArchitecture(ground);storageArchitecture(ground);','studyArchitecture(ground);storageArchitecture(ground);hallArchitecture(ground);')
