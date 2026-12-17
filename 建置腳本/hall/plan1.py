import base64,json
B=__import__('os').path.abspath(__file__).split('/建置腳本/')[0]+'/'; SP=B+'建置腳本/hall/'
HW,HD=2144,256; X0,Y0=24,250; TW=HW+48
WALL,DAM,WAIN,TRIM,FL,DIA='#b49f86','#a8927a','#5a3f2c','#4a3426','#cdbfab','#2b2622'
GREEN,GOLD,CELA,BLUE,WOOD,DK='#3f5a4a','#c9a65a','#a9c3a8','#6f8fb5','#8a5a3a','#4a3a30'
o=[]
R=lambda x,y,w,h,f,st='none',sw=0,rx=0,op=1:o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{st}" stroke-width="{sw}" fill-opacity="{op}"/>')
T=lambda x,y,t,s=15,c='#2a1d16',a='middle':o.append(f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{c}">{t}</text>')
def marble(x,y,w,h):
    R(x,y,w,h,FL)
    for gx in range(0,w+1,128):
        o.append(f'<line x1="{x+gx}" y1="{y}" x2="{x+gx}" y2="{y+h}" stroke="#b5a793" stroke-width="2"/>')
    for gy in range(0,h+1,128):
        o.append(f'<line x1="{x}" y1="{y+gy}" x2="{x+w}" y2="{y+gy}" stroke="#b5a793" stroke-width="2"/>')
    for gx in range(0,w+1,128):
        for gy in range(0,h+1,128):
            o.append(f'<path d="M{x+gx} {y+gy-9}L{x+gx+9} {y+gy}L{x+gx} {y+gy+9}L{x+gx-9} {y+gy}z" fill="{DIA}"/>')
R(0,0,TW,1500,'#181411')
EX,EY=X0+928,Y0+HD          # 入口通道左上（入口 384 寬，通道 160 + 入口 256）
# 地板
marble(X0,Y0,HW,HD); marble(EX,EY,384,416)
# 走廊長地毯（深綠＋黃銅邊）
R(X0+120,Y0+105,HW-240,90,GOLD,rx=3); R(X0+126,Y0+111,HW-252,78,GREEN,rx=2)
for x in range(160,HW-160,96): o.append(f'<path d="M{X0+x} {Y0+150-14}L{X0+x+14} {Y0+150}L{X0+x} {Y0+150+14}L{X0+x-14} {Y0+150}z" fill="{GOLD}" fill-opacity=".7"/>')
# 入口地板的黃銅羅盤
cx,cy=EX+192,EY+160+120
for r,c in ((70,GOLD),(62,'#e2d6c2'),(44,DIA),(38,'#e2d6c2')): o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{r*1.4}" ry="{r}" fill="{c}"/>')
o.append(f'<path d="M{cx} {cy-58}L{cx+12} {cy}L{cx} {cy+58}L{cx-12} {cy}z M{cx-80} {cy}L{cx} {cy-9}L{cx+80} {cy}L{cx} {cy+9}z" fill="{GOLD}"/>')
# 背牆：暖灰褐壁紙＋深胡桃護牆板，三扇門
R(X0,Y0-224,HW,224,WALL); R(X0,Y0-224,HW,18,TRIM); R(X0,Y0-84,HW,84,WAIN); R(X0,Y0-88,HW,6,GOLD)
for x in range(0,HW,64):
    for y in (-180,-130):
        o.append(f'<path d="M{X0+x+32} {Y0+y-14}L{X0+x+44} {Y0+y}L{X0+x+32} {Y0+y+14}L{X0+x+20} {Y0+y}z" fill="{DAM}"/>')
for a,b,t in ((32,224,'門：往客廳'),(992,1248,'門：往爺爺病房（送禮）'),(1888,2080,'門：往書房')):
    R(X0+a,Y0-224,b-a,224,'#2a211b'); R(X0+a-6,Y0-224,6,224,TRIM); R(X0+b,Y0-224,6,224,TRIM)
    L_=len(t)*15+16; R(X0+(a+b)/2-L_/2,Y0-150,L_,26,'#181411',rx=5,op=.9); T(X0+(a+b)/2,Y0-131,t,15,'#f1e4cc')
# 前牆只畫牆頂，三個開口
cap=[(0,480),(672,928),(1312,1568),(1760,HW)]
for a,b in cap: R(X0+a,Y0+HD,b-a,24,TRIM)
for a,b,t in ((480,672,'往廚房'),(1568,1760,'往儲藏室')):
    marble(X0+a,Y0+HD,b-a,70); R(X0+a,Y0+HD,b-a,70,'#181411',op=.25); T(X0+(a+b)/2,Y0+HD+50,'↓ '+t,17,'#f1e4cc')
R(0,Y0-224,24,HD+248,TRIM); R(TW-24,Y0-224,24,HD+248,TRIM)
# 入口兩側牆頂、前牆（大門）
R(EX-24,EY+24,24,416,TRIM); R(EX+384,EY+24,24,416,TRIM)
R(EX-24,EY+416,120,24,TRIM); R(EX+288,EY+416,120,24,TRIM)
R(EX+96,EY+412,192,32,'#6b4a2e','#1f150f',2.5,3); R(EX+190,EY+412,4,32,'#1f150f'); R(EX+150,EY+422,6,12,GOLD); R(EX+228,EY+422,6,12,GOLD)
R(EX+110,EY+384,164,26,'#7a5f45',rx=4)
T(EX+192,EY+472,'雙開大門（往屋外）',16,'#f1e4cc')
def box(x,feet,w,h,lines,fill,dark,ox=X0,oy=Y0,op=.96):
    X,Y=ox+x-w/2,oy+feet-h
    R(X,Y,w,h,fill,'#1f150f',2.5,5,op)
    for i,t in enumerate(lines): T(X+w/2,Y+h/2+5+(i-(len(lines)-1)/2)*18,t,15 if w>70 else 13,'#fff6e2' if dark else '#2a1d16')
# 牆上
for x in (430,950,1275,1850): box(x,-50,56,62,['壁燈'],'#f3e3b0',0)
box(600,-92,180,110,['開幕剪綵','大合照'],'#d8c9a5',0); box(1640,-92,200,100,['和名人的','合照牆'],'#d8c9a5',0)
# 背牆
box(300,52,70,150,['青花','落地瓶'],BLUE,1); box(900,52,70,150,['青花','落地瓶'],BLUE,1); box(2110,52,60,150,['青花瓶'],BLUE,1)
box(600,50,150,120,['半月桌','蝴蝶蘭、銅盤'],WOOD,1); box(1420,46,220,170,['花鳥屏風','（金漆）'],'#b48a4a',1); box(1760,56,90,120,['招財','金蟾'],GOLD,0)
# 前牆
box(240,244,100,110,['盆景','雕花木座'],GREEN,1); box(800,240,70,150,['百合','銅花台'],CELA,0)
box(1440,246,100,170,['發財樹','大盆栽'],GREEN,1); box(1950,238,150,150,['一帆風順','木雕帆船'],WOOD,1)
# 入口
box(40,360,60,170,['鞋','櫃'],DK,1,EX,EY); box(345,270,60,150,['衣帽架','帽子大衣'],WOOD,1,EX,EY); box(330,396,70,100,['郵件台','一疊信'],WOOD,1,EX,EY)
pl='data:image/png;base64,'+base64.b64encode(open(B+'grandpa-art/approved/jiahao-down.png','rb').read()).decode()
o.append(f'<image x="{X0+1120-35}" y="{Y0+170-150}" width="70" height="150" href="{pl}" style="image-rendering:pixelated"/>')
# 標題
T(X0+HW/2,Y0+HD-22,'前廳走廊　2144 × 256',22,'#f1e4cc'); T(EX+192,EY+120,'豪宅入口',22,'#2a1d16'); T(EX+192,EY+146,'384 × 256（加上通道 160）',15,'#2a1d16')
LY=EY+520; sw=[(WALL,'牆：暖灰褐花紋壁紙＋深胡桃護牆板'),(FL,'地板：暖灰米大理石＋黑色小菱形（走廊、入口共用）'),(GREEN,'走廊長地毯：深綠＋黃銅邊'),(GOLD,'點綴：黃銅、青花瓷、青瓷綠')]
for i,(c,t) in enumerate(sw):
    x=40+i%2*1060; y=LY+i//2*52; R(x,y,46,34,c,'#000',1,4); T(x+60,y+25,t,21,'#f1e4cc','start')
notes=['① 沒有搜索點：企劃書規定道具只放四個私人房間，走廊和入口只負責連接和氣氛',
 '② 家具都貼牆，走道最窄還有 154px，地毯中間永遠淨空；六個門口前面都不放東西',
 '③ 每個門口旁邊都有一件好認的地標：客廳＝青花瓶、病房＝半月桌和屏風、書房＝金蟾、廚房＝百合、入口＝羅盤、儲藏室＝發財樹',
 '④ 從病房門口走到最遠的客廳門 3.7 秒；入口通道到大門 1.3 秒']
for i,t in enumerate(notes): T(40,LY+130+i*40,t,21,'#f1e4cc','start')
TH=LY+300
sv=f'<svg xmlns="http://www.w3.org/2000/svg" width="{TW}" height="{TW}" viewBox="0 0 {TW} {TW}" font-family="PingFang TC, sans-serif" font-weight="600"><rect width="{TW}" height="{TW}" fill="#181411"/><g transform="translate(0,{(TW-TH)//2})">{"".join(o)}</g></svg>'
open(SP+'plan1.svg','w',encoding='utf8').write(sv)
