# 由 addkit.py 在寫檔前 exec：s, rep, dim, P, spec, base64, B 都已存在
# 新書房（2026-12-16，s2-）；舊家具版本見 addstudy_舊家具.py。位置與搜索點同 study/layout2.json
floor=[('s2-bookwall',136,20,'s2_bookwall'),('s2-credenza',440,20,'s2_credenza'),('s2-trophy',650,20,'s2_trophy'),('s2-safecab',898,20,'s2_safecab'),
 ('s2-bosschair',470,120,'s2_bosschair'),('s2-desk',470,225,'s2_desk'),('s2-guestchair',420,300,'s2_guestchair'),('s2-guestchair',522,300,'s2_guestchair'),
 ('s2-chaise',55,300,'s2_chaise_side'),('s2-cranelamp',140,170,'s2_cranelamp'),('s2-humidor',70,420,'s2_humidor'),('s2-plant',205,430,'s2_plant'),
 ('s2-secretary',915,330,'s2_secretary_side'),('s2-birdcage',760,200,'s2_birdcage'),('s2-bin',640,262,'s2_bin'),
 ('s2-chess',780,420,'s2_chess'),('s2-drum',712,426,'s2_drum'),('s2-drum',848,426,'s2_drum'),('s2-ledgers',565,432,'s2_ledgers')]
wall=[('s2-window',775,-40),('s2-sconce',300,-120),('s2-sconce',580,-120),('s2-horses',440,-116)]
rug=('s2-rug',470,230)  # 地毯：中心 x、中心 y，畫在地板上
ids=sorted({f[0] for f in floor}|{w[0] for w in wall}|{rug[0]})
data={k:base64.b64encode(open(P(k),'rb').read()).decode() for k in ids}
data['st-wall']=base64.b64encode(open(B+'牆面測試/書房牆.png','rb').read()).decode()
data['st-floor']=base64.b64encode(open(B+'地板測試/書房地板.png','rb').read()).decode()
rep('const lvData={','const lvData={'+', '.join('"%s": "%s"'%kv for kv in data.items())+', ')
rep('const study=room("書房",2432,576,960,768,"#425b50");','const study=room("書房",2432,896,15*TILE,7*TILE,"#425b50");')
rows=[]
for k,cx,feet,t in floor:
    w,h=dim(P(k)); fp=spec[t]['footprint']; fw,fh=min(fp[0],w),fp[1]
    rows.append('["%s",%d,%d,%d,%d,%d,%d]'%(k,cx-w//2,feet,cx-fw//2,feet-fh,fw,fh))
import re as _re2
_ks=_re2.search(r'const kitchenStart=ktLocal\(\d+,\d+\);',s).group(0)  # 廚房出生點由 kit/layout2.json 決定
rep(_ks,_ks+'''
// ── 書房 ──
const stLocal=(x,y)=>({x:study.x+x,y:study.y+y});
lvSprites.push(...['''+','.join(rows)+'''].map(([id,x,feet,l,t,w,h])=>({id,x:study.x+x,feet:study.y+feet,hit:{...stLocal(l,t),w,h}})));
const studyStart=stLocal(330,350);''')
rep(' [study,["輪播相框","舊照片","紀念鋼筆","書信","老唱片"]],\n','')
rep('// Room-specific furniture placeholders','''for(const [name,x,y] of [["佛經 DVD",136,64],["舊照片",440,64],["紀念鋼筆",310,210],["象棋殘局",780,350],["輪播相框",650,64],["年菜禮盒",898,64],
 ["書信",850,280],["鳥飼料",760,250],["老花眼鏡",135,260],["超鹹的醬油",130,400],["翻米缸的腳印",640,312],["老唱片",565,380]])spots.push({name,room:study,...stLocal(x,y)});
// Room-specific furniture placeholders''')
rep('  if(r===bedroom||r===living||r===kitchen)continue;','  if(r===bedroom||r===living||r===kitchen||r===study)continue;')
rep('  if(s.room===living||s.room===kitchen)continue;','  if(s.room===living||s.room===kitchen||s.room===study)continue;')
rep('livingArchitecture(ground);kitchenArchitecture(ground);','livingArchitecture(ground);kitchenArchitecture(ground);studyArchitecture(ground);')
wl=';'.join('g.drawImage(lvImg["%s"],x+%d-lvImg["%s"].width/2,y+(%d)-lvImg["%s"].height)'%(k,cx,k,b,k) for k,cx,b in wall)
rep('function drawBlock(g,b){','''// 書房建築：深鼠尾草綠牆＋胡桃木護牆板、人字拼地板；左門通前廳、前牆門通儲藏室
const stSide=area(study.x-32,study.y+256,32,192),stDoor=area(study.x+320,study.y+study.h,192,WALL);
function stFloor(g,b){
 const im=lvImg["st-floor"];
 for(let y=study.y-2*128;y<b.y+b.h;y+=128)for(let x=study.x-128;x<b.x+b.w;x+=128){
  const l=Math.max(x,b.x),t=Math.max(y,b.y),w=Math.min(x+128,b.x+b.w)-l,h=Math.min(y+128,b.y+b.h)-t;
  if(w>0&&h>0)g.drawImage(im,l-x,t-y,w,h,l,t,w,h);
 }
}
function stCaps(g){
 const {x,y,w,h}=study,im=lvImg["st-wall"];
 trim(g,x+w+CAP,y-WALL,WALL+h+CAP,true,im);
 g.save();g.beginPath();g.rect(x-CAP,y-WALL,CAP,WALL+256);g.clip();trim(g,x-CAP,y-WALL,WALL+h+CAP,false,im);g.restore();
 box(g,area(x-CAP,y+254,CAP,2),"#2a1a12");
}
function stFrontWall(g){
 const {x,y,w,h}=study,front=y+h,im=lvImg["st-wall"];
 for(const [left,right] of [[x-CAP,stDoor.x],[stDoor.x+stDoor.w,x+w+CAP]]){
  g.save();g.beginPath();g.rect(left,front,right-left,WALL);g.clip();
  wallRow(g,left-116,right+128,front,0,im);g.restore();
  g.fillStyle="rgba(30,18,10,.30)";g.fillRect(left,front+CAP,right-left,5);
  g.fillStyle="rgba(30,18,10,.14)";g.fillRect(left,front+CAP+5,right-left,5);
  for(const end of [left,right-2])box(g,area(end,front+CAP,2,WALL-CAP),"#2a1a12");
 }
 stCaps(g);
 trim(g,stDoor.x,front,CAP,true,im);trim(g,stDoor.x+stDoor.w,front,CAP,false,im);
}
let stFront=null;
function stFrontLayer(g){
 const left=study.x-CAP,top=study.y+study.h;
 if(!stFront){
  stFront=document.createElement("canvas");stFront.width=study.w+2*CAP;stFront.height=WALL;
  const c=stFront.getContext("2d");c.imageSmoothingEnabled=false;c.translate(-left,-top);stFrontWall(c);
 }
 g.drawImage(stFront,left,top);
}
function studyArchitecture(g){
 const {x,y,w}=study,back=y-WALL,im=lvImg["st-wall"];
 stFloor(g,study);stFloor(g,stSide);stFloor(g,stDoor);
 '''+'g.drawImage(lvImg["%s"],x+%d-Math.floor(lvImg["%s"].width/2),y+%d-Math.floor(lvImg["%s"].height/2));'%(rug[0],rug[1],rug[0],rug[2],rug[0])+'''
 wallRow(g,x,x+w,back,0,im);
 for(const left of [x-CAP,x+w])g.drawImage(im,0,0,CAP,CAP,left,back,CAP,CAP);
 stCaps(g);
 '''+wl+''';
 stFrontWall(g);
}
function drawBlock(g,b){''')
rep(' const cr=currentRoom(),shown=!editor.active&&(cr===living||cr===kitchen)?cr:bedroom;',' const cr=currentRoom(),shown=!editor.active&&[living,kitchen,study].includes(cr)?cr:bedroom;')
rep('[kitchen.y+kitchen.h+WALL-1,()=>ktFrontLayer(ctx)]);','[kitchen.y+kitchen.h+WALL-1,()=>ktFrontLayer(ctx)],[study.y+study.h+WALL-1,()=>stFrontLayer(ctx)]);')
rep('if(currentRoom()!==living&&currentRoom()!==kitchen)Object.assign','if(![living,kitchen,study].includes(currentRoom()))Object.assign')
rep('["go-kitchen",kitchenStart],','["go-kitchen",kitchenStart],["go-study",studyStart],')
rep('<button id="go-kitchen">到廚房</button>','<button id="go-kitchen">到廚房</button><button id="go-study">到書房</button>')
rep('[bedroom,living,kitchen].map(r=>area(r.x,r.y+r.h,r.w,BEHIND))','[bedroom,living,kitchen,study].map(r=>area(r.x,r.y+r.h,r.w,BEHIND))')
rep('[bedroom,living,kitchen].includes(r)&&contains(area(','[bedroom,living,kitchen,study].includes(r)&&contains(area(')

# 前牆只留牆頂：下方立面不畫
rep('const BEHIND=80;','const BEHIND=38;')
rep('const world=document.createElement("canvas");world.width=WORLD_W;','''// 前牆只畫牆頂飾條（CAP），下方立面不畫
function capOnly(fn,r){return g=>{g.save();g.beginPath();g.rect(r.x-CAP-2,r.y+r.h,r.w+2*CAP+4,CAP);g.clip();fn(g);g.restore();};}
frontWall=capOnly(frontWall,bedroom);lvFrontWall=capOnly(lvFrontWall,living);ktFrontWall=capOnly(ktFrontWall,kitchen);stFrontWall=capOnly(stFrontWall,study);
const world=document.createElement("canvas");world.width=WORLD_W;''')
rep(' ["plant",2,427,44,290,56,30],',' ["plant",2,318,44,288,56,30],')

exec(open(__import__('os').path.abspath(__file__).split('/建置腳本/')[0]+'/'+'建置腳本/map/addmap.py',encoding='utf8').read())

exec(open(__import__('os').path.abspath(__file__).split('/建置腳本/')[0]+'/'+'建置腳本/store/addstorage.py',encoding='utf8').read())
exec(open(__import__('os').path.abspath(__file__).split('/建置腳本/')[0]+'/'+'建置腳本/hall/addhall.py',encoding='utf8').read())
exec(open(__import__('os').path.abspath(__file__).split('/建置腳本/')[0]+'/'+'建置腳本/door/adddoor.py',encoding='utf8').read())
exec(open(__import__('os').path.abspath(__file__).split('/建置腳本/')[0]+'/'+'建置腳本/hero/addhero.py',encoding='utf8').read())
