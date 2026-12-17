# 新版整體地圖：病房出發、橫向走廊、無捷徑
# 2026-12-13 走廊以下整排下移 128：房間前牆和走廊之間留滿 224 的走廊後牆
rep('const bedroom=room("爺爺病房",1440,576,','const bedroom=room("爺爺病房",1440,1024,')
rep('const hall=room("中央前廳",1248,1120,1152,1184,','const hall=room("前廳走廊",704,1568,2144,256,')
rep('const living=room("客廳",192,896,','const living=room("客廳",352,896,')
rep('const kitchen=room("廚房",192,1792,','const kitchen=room("廚房",352,2080,')
rep('const study=room("書房",2432,896,','const study=room("書房",2272,896,')
rep('const storage=room("儲藏室",2432,1792,896,704,','const storage=room("儲藏室",2272,2080,960,448,')
rep('const entry=room("豪宅入口",1632,2496,384,192,','const entry=room("豪宅入口",1632,1984,384,256,')
rep('const bedroomDoor=area(bedroom.x+4*TILE,bedroom.y+bedroom.h,4*TILE,WALL);','const bedroomDoor=area(bedroom.x+4*TILE,bedroom.y+bedroom.h,4*TILE,WALL);')
i=s.index('const passages=['); j=s.index('];',i)+2
s=s[:i]+'''// 門：上排從房間前牆出來、下排穿過後牆進去（都接前廳走廊）
const passages=[bedroomDoor,area(living.x+384,living.y+living.h,192,WALL),area(study.x+320,study.y+study.h,192,WALL),
 area(kitchen.x+832,hall.y+hall.h,192,kitchen.y-hall.y-hall.h),area(storage.x,hall.y+hall.h,192,storage.y-hall.y-hall.h),
 area(entry.x,hall.y+hall.h,entry.w,entry.y-hall.y-hall.h)];'''+s[j:]
# 側門全部封起來
rep('lvSide=area(living.x+living.w,living.y+256,32,192);','lvSide=area(0,0,0,0);')
rep('lvDoor=area(living.x+384,living.y+living.h,192,WALL)','lvDoor=area(living.x+384,living.y+living.h,192,WALL)')
rep(' g.save();g.beginPath();g.rect(x+w,y-WALL,CAP,WALL+256);g.clip();\n trim(g,x+w+CAP,y-WALL,WALL+h+CAP,true,lvImg.wall);g.restore();\n box(g,area(x+w,y+254,CAP,2),"#2a1a12");',
    ' trim(g,x+w+CAP,y-WALL,WALL+h+CAP,true,lvImg.wall);')
rep('const ktBackDoor=area(kitchen.x+384,kitchen.y-WALL,192,WALL),ktSide=area(kitchen.x+kitchen.w,kitchen.y+128,32,192);',
    'const ktBackDoor=area(kitchen.x+832,kitchen.y-WALL,192,WALL),ktSide=area(0,0,0,0);')
rep(''' for(const [top,bottom] of [[y-WALL,y+128],[y+320,y+h+CAP]]){
  g.save();g.beginPath();g.rect(x+w,top,CAP,bottom-top);g.clip();trim(g,x+w+CAP,y-WALL,WALL+h+CAP,true,im);g.restore();
 }
 box(g,area(x+w,y+126,CAP,2),"#2a1a12");box(g,area(x+w,y+320,CAP,2),"#2a1a12");''',' trim(g,x+w+CAP,y-WALL,WALL+h+CAP,true,im);')
rep('const stSide=area(study.x-32,study.y+256,32,192),stDoor=area(study.x+320,study.y+study.h,192,WALL);',
    'const stSide=area(0,0,0,0),stDoor=area(study.x+320,study.y+study.h,192,WALL);')
rep(' g.save();g.beginPath();g.rect(x-CAP,y-WALL,CAP,WALL+256);g.clip();trim(g,x-CAP,y-WALL,WALL+h+CAP,false,im);g.restore();\n box(g,area(x-CAP,y+254,CAP,2),"#2a1a12");',
    ' trim(g,x-CAP,y-WALL,WALL+h+CAP,false,im);')
# 舊廚房（k-）後牆：灶台、檯面、碗盤櫃往左移 213，讓出右上角的門
for a,b in (('["k-stove",597,20,597,','["k-stove",384,20,384,'),('["k-counter",734,20,734,','["k-counter",521,20,521,'),('["k-dishcab",855,20,855,','["k-dishcab",642,20,642,'),
            ('x+672-lvImg["k-hood"]','x+459-lvImg["k-hood"]'),('x+786-lvImg["k-spice"]','x+573-lvImg["k-spice"]'),
            ('["湯品",658,64]','["湯品",445,64]'),('["熱茶",788,64]','["熱茶",575,64]'),('["空紅包",932,64]','["空紅包",719,64]')):
    if '"k-stove"' in s: rep(a,b)   # 新廚房 kt2- 的配置本來就讓出右上角的門，不用移
# 前牆只剩牆頂：牆頂以下的人物要畫在牆頂前面
for r,f in (('living','lvFrontLayer'),('kitchen','ktFrontLayer'),('study','stFrontLayer'),('bedroom','frontWallLayer')):
    rep('[%s.y+%s.h+WALL-1,()=>%s(ctx)]'%(r,r,f),'[%s.y+%s.h+BEHIND,()=>%s(ctx)]'%(r,r,f))
# 開場從病房出發
rep('hallStart={x:1824,y:2096};','hallStart=bedroomStart;')
rep('const state={player:{...livingStart,facing:"down"}','const state={player:{...bedroomStart,facing:"down"}')
rep('const storageKey="grandpa-bedroom-layout-v26";','const storageKey="grandpa-bedroom-layout-v38map";')
