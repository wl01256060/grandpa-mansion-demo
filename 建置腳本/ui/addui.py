# 由 addkit.py 最後 exec：s、rep、B 都已存在
# 遊戲 UI（2026-12-19 使用者給的白板草圖；左上角對話框先不做）。直接畫在遊戲畫面 canvas 上，全螢幕也跟著走。
#   右上：天數、倒數（時間）、小地圖
#   底部合成一整條：玩家（1P）｜目前持有｜爺爺（HP 條＋心情）｜孝心排行
#   場景裡：靠近搜索點／送禮位置時，頭上浮出「E 搜索」「E 送禮」提示泡泡（企劃書 UI-10）
# 規格照企劃書 UI-03～UI-10：HP 條綠→紅、心情表情 5 種、排行榜皇冠＋名次＋愛心分數。
# 2026-12-19 使用者：顏色太不明顯 → 改米白底深棕粗框；再來「活潑明亮一點」，照使用者給的參考圖（建置腳本/ui/ref-ui.png）
#   只取風格（明亮奶油色、粗框、ChatGPT 生的圖示）；使用者要求版面維持最初草圖：右上時間＋地圖，底部合成一條。
# 圖示用 ChatGPT 生的圖示表（建置腳本/ui/原圖/ui-icons.png → cut_icons.py → 建置腳本/ui/icons/*.png）；缺圖時退回 emoji。
# 頭像由 建置腳本/ui/heads.py 從角色參考圖裁出（72×72）。
# demo 的數值是示意：送一次禮，琪琪孝心 +10、爺爺心情好一點；其他三人的分數固定。
import base64, os
U = B+'建置腳本/ui/heads/'; I = B+'建置腳本/ui/icons/'
b64 = lambda f: base64.b64encode(open(f, 'rb').read()).decode()
T = B+'建置腳本/ui/items/'   # 20 個搜索道具圖，64×64 像素格（cut_icons.py 切的，照家具風格 1:1 畫）
items = sorted(f[:-4] for f in os.listdir(T) if f.endswith('.png')) if os.path.isdir(T) else []
icons = sorted(f[:-4] for f in os.listdir(I) if f.endswith('.png')) if os.path.isdir(I) else []
rep('const lvData={', 'const lvData={'+''.join('"ui-%s": "%s", ' % (k, b64(U+k+'.png')) for k in ['qiqi', 'jiahao', 'meiling', 'guanyu', 'grandpa'])
    + ''.join('"ic-%s": "%s", ' % (k, b64(I+k+'.png')) for k in icons)
    + ''.join('"it-%s": "%s", ' % (k, b64(T+k+'.png')) for k in items))
# 狀態：爺爺 HP、心情（0～4）、各玩家孝心
rep('found:new Set(),finish:0,ended:false};', 'found:new Set(),finish:0,ended:false,hp:68,mood:2,score:{qiqi:0,jiahao:24,meiling:31,guanyu:12}};')
rep('held:null,gifts:0,found:new Set(),finish:timed?performance.now()+90000:0,ended:false});',
    'held:null,gifts:0,found:new Set(),finish:timed?performance.now()+90000:0,ended:false,hp:68,mood:2,score:{qiqi:0,jiahao:24,meiling:31,guanyu:12}});')
rep('if(ready()&&state.held){state.gifts++;',
    'if(ready()&&state.held){state.gifts++;state.score.qiqi+=10;state.mood=Math.min(4,state.mood+1);uiFlash=performance.now();')
rep(' if(editor.active)paintEditor();\n minimap();\n}', ' if(editor.active)paintEditor();\n minimap();\n if(!editor.active&&!state.overview){drawPrompt();drawUI(width);}\n}')
s = s.replace('function minimap(){', r'''let uiFlash=0;
const UI={ink:"#4a2a17",cream:"#fff6df",cream2:"#f6dfb2",gold:"#f2b53a",orange:"#f2862a",text:"#4a2a17",dim:"#8a6342",green:"#45b04a",red:"#e5483a"};
const PLAYERS=[["qiqi","琪琪","1P"],["meiling","美玲","2P"],["jiahao","家豪","3P"],["guanyu","冠宇","4P"]];
const MOODS=[["😡","生氣"],["😒","不爽"],["😐","普通"],["😊","開心"],["😆","超開心"]];
const uiFont=(size,w=800)=>w+" "+size+"px system-ui,'PingFang TC',sans-serif";
function uiText(g,s,x,y,size,color=UI.text,align="left",w=800){g.font=uiFont(size,w);g.textAlign=align;g.textBaseline="middle";g.fillStyle=color;g.fillText(s,x,y);}
function uiOut(g,s,x,y,size,color,align="left",w=900,o=UI.ink){g.font=uiFont(size,w);g.textAlign=align;g.textBaseline="middle";g.lineJoin="round";g.lineWidth=5;g.strokeStyle=o;g.strokeText(s,x,y);g.fillStyle=color;g.fillText(s,x,y);}
// 圖示：有 ChatGPT 生的圖就用，沒有就畫 emoji。(cx,cy) 置中，size 是最長邊
function uiIcon(g,id,emoji,cx,cy,size){const im=lvImg["ic-"+id];if(im){const r=size/Math.max(im.width,im.height),w=Math.round(im.width*r),h=Math.round(im.height*r);g.imageSmoothingEnabled=true;g.imageSmoothingQuality="high";g.drawImage(im,Math.round(cx-w/2),Math.round(cy-h/2),w,h);g.imageSmoothingEnabled=false;}else{g.font=Math.round(size*.85)+"px system-ui";g.textAlign="center";g.textBaseline="middle";g.fillText(emoji,cx,cy+1);}}
// 奶油色卡片：深棕粗框＋下方厚陰影＋內圈金線，上亮下暖的漸層
function uiCard(g,x,y,w,h,r=16,top=UI.cream,bot=UI.cream2){
 g.fillStyle="#00000040";g.beginPath();g.roundRect(x+2,y+6,w,h,r);g.fill();
 const gr=g.createLinearGradient(0,y,0,y+h);gr.addColorStop(0,top);gr.addColorStop(1,bot);
 g.fillStyle=gr;g.beginPath();g.roundRect(x,y,w,h,r);g.fill();g.lineWidth=4;g.strokeStyle=UI.ink;g.stroke();
 g.lineWidth=2;g.strokeStyle="#e9b85c";g.beginPath();g.roundRect(x+5,y+5,w-10,h-10,Math.max(4,r-5));g.stroke();
}
function uiTab(g,s,cx,cy,size=15){g.font=uiFont(size);const w=g.measureText(s).width+30;uiCard(g,cx-w/2,cy-15,w,30,15,"#fffaf0","#f8e6c0");uiText(g,s,cx,cy+1,size,UI.text,"center");}
function uiHead(g,id,cx,cy,r,ring=UI.gold){
 g.fillStyle=UI.ink;g.beginPath();g.arc(cx,cy+3,r+4,0,Math.PI*2);g.fill();
 g.save();g.beginPath();g.arc(cx,cy,r,0,Math.PI*2);g.fillStyle="#ffe7b8";g.fill();g.clip();g.imageSmoothingEnabled=true;g.drawImage(lvImg["ui-"+id],cx-r,cy-r,r*2,r*2);g.restore();
 g.lineWidth=4;g.strokeStyle=UI.ink;g.beginPath();g.arc(cx,cy,r+2,0,Math.PI*2);g.stroke();g.lineWidth=2.5;g.strokeStyle=ring;g.beginPath();g.arc(cx,cy,r-.5,0,Math.PI*2);g.stroke();
}
function uiSignal(g,x,y){if(lvImg["ic-signal"]){uiIcon(g,"signal","",x+12,y-6,26);return;}for(let i=0;i<4;i++){g.fillStyle=UI.green;g.strokeStyle=UI.ink;g.lineWidth=1.5;g.beginPath();g.roundRect(x+i*7,y-6-i*4,5,8+i*4,1.5);g.fill();g.stroke();}}
function hpColor(p){const a=[69,176,74],b=[229,72,58],t=1-p;return "rgb("+a.map((v,i)=>Math.round(v+(b[i]-v)*t)).join(",")+")";}
// 場景裡的互動提示泡泡（在世界座標下畫）
function drawPrompt(){
 const p=state.player,now=performance.now(),bob=Math.sin(now/220)*3;let at=null,label="";
 if(ready()&&state.held){at=gift;label="送禮";}
 else{let best=81;for(const t of spots)if(!state.found.has(t)){const d=Math.hypot(t.x-p.x,t.y-p.y);if(d<best){best=d;at=t;label="搜索";}}}
 if(!at)return;
 const g=ctx,x=Math.round(at.x),y=Math.round(at.y-46+bob);g.save();g.font=uiFont(17);const w=g.measureText(label).width+56;
 g.fillStyle="#00000040";g.beginPath();g.roundRect(x-w/2+2,y-18+4,w,36,18);g.fill();
 g.fillStyle=UI.ink;g.beginPath();g.roundRect(x-w/2,y-18,w,36,18);g.fill();
 g.beginPath();g.moveTo(x-8,y+17);g.lineTo(x,y+27);g.lineTo(x+8,y+17);g.fill();
 if(lvImg["ic-key"])uiIcon(g,"key","",x-w/2+20,y,26);else{g.fillStyle=UI.cream;g.strokeStyle="#b98d5b";g.lineWidth=2;g.beginPath();g.roundRect(x-w/2+7,y-12,24,24,5);g.fill();g.stroke();uiText(g,"E",x-w/2+19,y+1,15,UI.ink,"center",900);}
 uiText(g,label,x-w/2+40,y+1,17,UI.cream,"left",800);uiIcon(g,"sparkle","✨",x+w/2-2,y-18,18);g.restore();
}
function drawUI(W){
 // 版面照最初的草圖：右上一塊時間＋小地圖；底下合成一整條（玩家｜目前持有｜爺爺｜孝心排行），用斜線分段。參考圖只取風格（明亮奶油色、粗框、圖示）。
 const g=ctx,now=performance.now(),k=Math.min(1,W/1000),H=scene.height/k;W=W/k;g.save();g.setTransform(k,0,0,k,0,0);g.imageSmoothingEnabled=false;
 // 右上：天數＋倒數
 const left=state.finish?Math.max(0,Math.ceil((state.finish-now)/1000)):60,low=state.finish&&left<=10;
 const tw=236,tx=W-tw-14,ty=14;uiCard(g,tx,ty,tw,54,16,low?"#ffe1d8":UI.cream,low?"#ffb9a6":UI.cream2);
 uiIcon(g,"calendar","📅",tx+26,ty+27,28);uiText(g,"第 1 天",tx+44,ty+28,19,UI.text,"left",900);
 g.strokeStyle="#d8b27a";g.lineWidth=2;g.beginPath();g.moveTo(tx+116,ty+12);g.lineTo(tx+116,ty+42);g.stroke();
 uiIcon(g,"stopwatch","⏱️",tx+138,ty+27,30);uiText(g,String(Math.floor(left/60)).padStart(2,"0")+":"+String(left%60).padStart(2,"0"),tx+tw-14,ty+29,25,low?UI.red:UI.text,"right",900);
 // 右上：小地圖
 const mf=0.0438,all=[...rooms,...passages],sx=14+Math.min(...all.map(r=>r.x))*mf-6,sy=8+Math.min(...all.map(r=>r.y))*mf-6,sw=Math.max(...all.map(r=>r.x+r.w))*mf+14+6-sx,sh=Math.max(...all.map(r=>r.y+r.h))*mf+8+6-sy,mh=Math.round((tw-20)*sh/sw);
 const my=ty+64;uiCard(g,tx,my,tw,mh+20,16);g.save();g.beginPath();g.roundRect(tx+10,my+10,tw-20,mh,9);g.clip();g.drawImage(mini,sx,sy,sw,sh,tx+10,my+10,tw-20,mh);g.restore();
 g.lineWidth=2.5;g.strokeStyle=UI.ink;g.beginPath();g.roundRect(tx+10,my+10,tw-20,mh,9);g.stroke();
 g.fillStyle=UI.cream;g.beginPath();g.arc(tx+tw-12,my+mh+12,15,0,Math.PI*2);g.fill();g.lineWidth=3;g.stroke();uiIcon(g,"magnifier","🔍",tx+tw-12,my+mh+12,20);
 // 底部：合成一條。寬螢幕時不拉滿，最寬 1040 置中（使用者：右邊不要那麼多空白）
 const bh=136,by=H-bh-12,bw=Math.min(W-24,1040),bx=Math.round((W-bw)/2);uiCard(g,bx,by,bw,bh,18);const cy=by+bh/2;let x=bx+16;
 const slash=x=>{g.strokeStyle=UI.ink;g.lineWidth=3;g.beginPath();g.moveTo(x+9,by+14);g.lineTo(x-9,by+bh-14);g.stroke();g.strokeStyle="#e9b85c";g.lineWidth=1.5;g.beginPath();g.moveTo(x+13,by+14);g.lineTo(x-5,by+bh-14);g.stroke();};
 // 玩家
 uiHead(g,"qiqi",x+44,cy-12,38,UI.orange);uiIcon(g,"1p","",x+12,by+16,40);
 g.fillStyle=UI.ink;g.beginPath();g.roundRect(x+6,by+bh-36,76,24,12);g.fill();uiText(g,"琪琪",x+34,by+bh-23,14,UI.cream,"center",900);uiIcon(g,"signal","",x+66,by+bh-25,16);
 x+=100;
 // 目前持有
 const held=state.held;g.fillStyle=held?"#fffaf0":"#f1ddb6";g.strokeStyle=held?UI.gold:"#c9a46a";g.lineWidth=held?3.5:2.5;g.beginPath();g.roundRect(x,by+10,140,bh-20,12);g.fill();g.stroke();
 uiText(g,"目前持有",x+12,by+25,12,UI.dim,"left",800);g.globalAlpha=held?1:.45;if(held&&lvImg["it-"+held]){g.imageSmoothingEnabled=false;g.drawImage(lvImg["it-"+held],x+38,by+33);}else uiIcon(g,held?"gift":"hand",held?"🎁":"✋",x+70,by+64,40);g.globalAlpha=1;
 uiText(g,held??"空手",x+70,by+bh-28,held&&held.length>6?13:16,held?UI.text:UI.dim,"center",900);
 x+=158;slash(x);x+=20;
 // 爺爺
 uiHead(g,"grandpa",x+36,cy-10,32);g.fillStyle=UI.ink;g.beginPath();g.roundRect(x+6,by+bh-36,60,24,12);g.fill();uiText(g,"爺爺",x+36,by+bh-23,14,UI.cream,"center",900);x+=82;
 const hp=state.hp/100,bw2=Math.max(130,Math.min(250,bx+bw-x-36-4*82));
 uiText(g,"HP",x,by+34,16,UI.text,"left",900);uiText(g,state.hp+"",x+bw2-36,by+34,19,UI.text,"right",900);uiText(g,"/100",x+bw2-34,by+36,12,UI.dim,"left",800);
 g.fillStyle="#5c3a24";g.beginPath();g.roundRect(x,by+50,bw2,20,10);g.fill();g.fillStyle=hpColor(hp);g.beginPath();g.roundRect(x,by+50,Math.max(12,bw2*hp),20,10);g.fill();
 g.fillStyle="#ffffff70";g.beginPath();g.roundRect(x+6,by+53,Math.max(0,bw2*hp-12),5,3);g.fill();g.lineWidth=3;g.strokeStyle=UI.ink;g.beginPath();g.roundRect(x,by+50,bw2,20,10);g.stroke();
 const [face,mood]=MOODS[state.mood];uiIcon(g,"mood"+state.mood,face,x+16,by+101,32);uiText(g,"心情："+mood,x+40,by+102,17,UI.text,"left",900);
 x+=bw2+22;slash(x);x+=20;
 // 孝心排行
 uiIcon(g,"crown","👑",x+12,by+20,24);uiText(g,"孝心排行",x+28,by+21,14,UI.text,"left",900);
 const rank=PLAYERS.map(p=>[...p,state.score[p[0]]]).sort((a,b)=>b[3]-a[3]),cw=Math.min(90,(bx+bw-x-10)/4);
 rank.forEach(([id,n,tag,sc],i)=>{const cx=x+cw*i+cw/2,me=id==="qiqi",flash=me&&now-uiFlash<900;
  if(me){g.fillStyle="#ffe9a8";g.beginPath();g.roundRect(cx-cw/2+3,by+34,cw-6,bh-46,12);g.fill();}
  uiHead(g,id,cx,cy,20,me?UI.orange:UI.gold);uiIcon(g,"rank"+(i+1),"",cx-20,cy-16,22);
  uiIcon(g,"heart","❤️",cx-14,by+bh-25,16);uiText(g,String(sc),cx-3,by+bh-24,16,flash?UI.green:UI.text,"left",900);});
 g.restore();
}
function minimap(){''', 1)
