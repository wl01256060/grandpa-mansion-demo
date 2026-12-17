# 儲藏室：豪宅收藏間
floor=[('h-curio',312,40,'h_curio'),('h-jewel',470,40,'h_jewel'),('h-chest',590,62,'h_chest'),('h-plan',735,58,'h_plan'),('h-shelf',866,46,'h_shelf'),
 ('h-wardrobe',922,376,'h_wardrobe'),('h-rugs',846,165,'h_rugs'),('h-jars',832,210,'h_jars'),('h-canes',900,430,'h_canes'),('h-horse',772,360,'h_horse'),
 ('h-crates',540,400,'h_crates'),('h-camphor',328,375,'h_camphor'),('h-model',440,232,'h_model'),('h-hamper',615,194,'h_hamper'),('h-boxes',700,245,'h_boxes'),
 ('h-frames',250,138,'h_frames'),('h-chair',70,170,'h_chair'),('h-chair',70,275,'h_chair'),('h-table',66,375,'h_table')]
wall=[('h-lamp',215,-110),('h-painting',634,-95)]
ids=sorted({f[0] for f in floor}|{w[0] for w in wall})
data={k:base64.b64encode(open(P(k),'rb').read()).decode() for k in ids}
data['sg-wall']=base64.b64encode(open(B+'牆面測試/儲藏室牆.png','rb').read()).decode()
data['sg-floor']=base64.b64encode(open(B+'地板測試/儲藏室地板.png','rb').read()).decode()
rep('const lvData={','const lvData={'+', '.join('"%s": "%s"'%kv for kv in data.items())+', ')
rows=[]
for k,cx,feet,t in floor:
    w,h=dim(P(k)); fp=spec[t]['footprint']; fw,fh=min(fp[0],w),fp[1]
    rows.append('["%s",%d,%d,%d,%d,%d,%d]'%(k,cx-w//2,feet,cx-fw//2,feet-fh,fw,fh))
rep('const studyStart=stLocal(330,350);','''const studyStart=stLocal(330,350);
// ── 儲藏室 ──
const sgLocal=(x,y)=>({x:storage.x+x,y:storage.y+y});
lvSprites.push(...['''+','.join(rows)+'''].map(([id,x,feet,l,t,w,h])=>({id,x:storage.x+x,feet:storage.y+feet,hit:{...sgLocal(l,t),w,h}})));
const storageStart=sgLocal(620,320);''')
rep(' [storage,["老伴織的毛毯","麻將牌","鮑魚罐頭","一週藥盒","長柄雨傘"]]\n','')
rep('spots.push({name,room:study,...stLocal(x,y)});','''spots.push({name,room:study,...stLocal(x,y)});
for(const [name,x,y] of [["玉貔貅",312,80],["名錶",470,80],["地契",590,100],["工地藍圖",735,96],["燕窩",866,84],["結婚照",250,172],
 ["舊相機",140,230],["建案模型",440,268],["老伴織的毛毯",328,410],["麻將牌",600,228],["打牌出老千的錄影",700,280],["紫檀拐杖",870,400]])spots.push({name,room:storage,...sgLocal(x,y)});''')
wl=';'.join('g.drawImage(lvImg["%s"],x+%d-lvImg["%s"].width/2,y+(%d)-lvImg["%s"].height)'%(k,cx,k,b,k) for k,cx,b in wall)
rep('// 前牆只畫牆頂飾條（CAP），下方立面不畫','''// 儲藏室建築：灰藍水泥漆牆、舊磨石子地；後牆左上角是門（往前廳走廊）
const sgBackDoor=area(storage.x,storage.y-WALL,192,WALL);
function sgFloor(g,b){
 const im=lvImg["sg-floor"];
 for(let y=storage.y-2*128;y<b.y+b.h;y+=128)for(let x=storage.x;x<b.x+b.w;x+=128){
  const l=Math.max(x,b.x),t=Math.max(y,b.y),w=Math.min(x+128,b.x+b.w)-l,h=Math.min(y+128,b.y+b.h)-t;
  if(w>0&&h>0)g.drawImage(im,l-x,t-y,w,h,l,t,w,h);
 }
}
function sgCaps(g){
 const {x,y,w,h}=storage,im=lvImg["sg-wall"];
 trim(g,x-CAP,y-WALL,WALL+h+CAP,false,im);trim(g,x+w+CAP,y-WALL,WALL+h+CAP,true,im);
}
function sgFrontWall(g){
 const {x,y,w,h}=storage,front=y+h,im=lvImg["sg-wall"];
 g.save();g.beginPath();g.rect(x-CAP,front,w+2*CAP,WALL);g.clip();
 wallRow(g,x-CAP-116,x+w+CAP+128,front,0,im);g.restore();
 g.fillStyle="rgba(30,24,20,.30)";g.fillRect(x-CAP,front+CAP,w+2*CAP,5);
 sgCaps(g);
}
let sgFront=null;
function sgFrontLayer(g){
 const left=storage.x-CAP,top=storage.y+storage.h;
 if(!sgFront){
  sgFront=document.createElement("canvas");sgFront.width=storage.w+2*CAP;sgFront.height=WALL;
  const c=sgFront.getContext("2d");c.imageSmoothingEnabled=false;c.translate(-left,-top);sgFrontWall(c);
 }
 g.drawImage(sgFront,left,top);
}
function storageArchitecture(g){
 const {x,y,w}=storage,back=y-WALL,im=lvImg["sg-wall"];
 sgFloor(g,storage);
 wallRow(g,x,x+w,back,0,im);
 sgFloor(g,sgBackDoor);
 box(g,area(sgBackDoor.x+sgBackDoor.w,back,2,WALL),"#3a261a");
 for(const left of [x-CAP,x+w])g.drawImage(im,0,0,CAP,CAP,left,back,CAP,CAP);
 sgCaps(g);
 '''+wl+''';
 sgFrontWall(g);
}
// 前牆只畫牆頂飾條（CAP），下方立面不畫''')
rep('stFrontWall=capOnly(stFrontWall,study);','stFrontWall=capOnly(stFrontWall,study);sgFrontWall=capOnly(sgFrontWall,storage);')
rep('if(r===bedroom||r===living||r===kitchen||r===study)continue;','if(r===bedroom||r===living||r===kitchen||r===study||r===storage)continue;')
rep('if(s.room===living||s.room===kitchen||s.room===study)continue;','if(s.room===living||s.room===kitchen||s.room===study||s.room===storage)continue;')
rep('kitchenArchitecture(ground);studyArchitecture(ground);','kitchenArchitecture(ground);studyArchitecture(ground);storageArchitecture(ground);')
rep('[living,kitchen,study].includes(','[living,kitchen,study,storage].includes(',2)
rep('[bedroom,living,kitchen,study].map(r=>area(','[bedroom,living,kitchen,study,storage].map(r=>area(')
rep('[bedroom,living,kitchen,study].includes(r)&&contains(area(','[bedroom,living,kitchen,study,storage].includes(r)&&contains(area(')
rep('[study.y+study.h+BEHIND,()=>stFrontLayer(ctx)]','[study.y+study.h+BEHIND,()=>stFrontLayer(ctx)],[storage.y+storage.h+BEHIND,()=>sgFrontLayer(ctx)]')
rep('["go-study",studyStart],','["go-study",studyStart],["go-storage",storageStart],')
rep('<button id="go-study">到書房</button>','<button id="go-study">到書房</button><button id="go-storage">到儲藏室</button>')
