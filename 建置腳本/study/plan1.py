import base64
B=__import__('os').path.abspath(__file__).split('/建置腳本/')[0]+'/'; SP=__import__('os').path.abspath(__file__).split('/建置腳本/')[0]+'/'+'建置腳本/study/'
W,H=960,448; X0,Y0=24,232; TW=W+48
WALLC,PANEL,FL1,FL2='#5f7a66','#4a3526','#8a6544','#7a5839'
GREEN,WAL,BRASS,LEA,IV,DK='#4f6b58','#5b3e2b','#c9a65a','#a8703f','#efe4cc','#3b3f45'
o=[]
R=lambda x,y,w,h,f,st='none',sw=0,rx=0,op=1:o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{st}" stroke-width="{sw}" fill-opacity="{op}"/>')
R(0,0,TW,1300,'#181411')
# 人字拼木地板（示意：深淺兩色長條）
for j in range(H//32):
    for i in range(W//64): R(X0+i*64,Y0+j*32,64,32,FL1 if (i+j)%2 else FL2,'#5a3d26',1)
# 左門（往前廳）y256-448、前門（往儲藏室）x320-512
for j in range(6): R(0,Y0+256+j*32,24,32,FL1 if j%2 else FL2)
# 背牆：上半深鼠尾草綠、下半胡桃木護牆板
R(X0,Y0-224,W,224,WALLC); R(X0,Y0-224,W,20,WAL)
R(X0,Y0-100,W,100,PANEL)
for x in range(X0+8,X0+W,80): R(x,Y0-90,68,80,'#5a4130','#2f2016',1.5,2)
# 前牆
R(0,Y0+H,TW,224,WALLC); R(0,Y0+H,TW,20,WAL); R(0,Y0+H+124,TW,100,PANEL)
R(X0+320,Y0+H,192,224,FL2)
# 側牆
R(0,Y0-224,24,224+256,WAL); R(TW-24,Y0-224,24,H+224,WAL)
def num(x,y,n): o.append(f'<circle cx="{x}" cy="{y}" r="13" fill="#b3325e" stroke="#fff" stroke-width="2"/><text x="{x}" y="{y+6}" font-size="16" text-anchor="middle" fill="#fff">{n}</text>')
def box(x,feet,w,h,lines,fill,dark,k):
    X,Y=X0+x,Y0+feet-h
    R(X,Y,w,h,fill,'#1f150f',2.5,5,.96)
    for i,t in enumerate(lines): o.append(f'<text x="{X+w/2}" y="{Y+h/2+5+(i-(len(lines)-1)/2)*18}" font-size="{15 if w>70 else 13}" text-anchor="middle" fill="{"#fff6e2" if dark else "#2a1d16"}">{t}</text>')
    if k: num(X+w-4,Y+4,k)
L=[ # 牆上
 (224,-96,124,104,['窗＋','墨綠絨布簾'],'#bcd0d6',0,0),(408,-132,160,80,['山水字畫'],IV,0,0),(576,-110,40,60,['壁','燈'],'#f3e3b0',0,0),(362,-110,40,60,['壁','燈'],'#f3e3b0',0,0),
 # 背牆
 (12,20,196,208,['大書櫃','（藏暗格）'],WAL,1,1),(214,20,60,110,['字畫缸'],'#d9d2bf',0,2),(696,20,180,208,['玻璃門','書櫃'],WAL,1,5),(880,20,70,96,['保險箱'],DK,1,6),
 (410,82,156,96,['皮革大班椅'],LEA,1,0),
 (360,214,256,118,['大書桌（抽屜）','檯燈、文件、鋼筆'],WAL,1,3),
 (412,296,62,74,['客椅','（背面）'],LEA,1,0),(504,296,62,74,['客椅','（背面）'],LEA,1,0),
 (90,206,130,92,['象棋桌'],WAL,1,4),(96,256,46,46,['凳'],WAL,1,0),(168,256,46,46,['凳'],WAL,1,0),
 (884,254,70,120,['檔案櫃'],WAL,1,7),(640,262,56,150,['鳥籠','（掛架）'],BRASS,0,8),
 (712,420,112,110,['閱讀','扶手椅'],GREEN,1,9),(828,420,62,60,['小圓几'],WAL,1,10),(892,430,44,150,['立','燈'],'#f3e3b0',0,0),
 (222,440,86,120,['大盆栽'],'#7fa36b',0,0),(560,440,92,56,['紙簍＋','舊報紙'],'#b9a27f',0,11),(110,440,88,64,['書報堆'],'#cfbf9c',0,12)]
for t in L: box(*t)
pl='data:image/png;base64,'+base64.b64encode(open(B+'grandpa-art/approved/jiahao-down.png','rb').read()).decode()
o.append(f'<image x="{X0+330-35}" y="{Y0+300-150}" width="70" height="150" href="{pl}" style="image-rendering:pixelated"/>')
def tag(x,y,t):
    L_=len(t)*15+14; o.append(f'<rect x="{x-L_/2}" y="{y-13}" width="{L_}" height="25" rx="5" fill="#181411" fill-opacity=".85"/><text x="{x}" y="{y+6}" font-size="15" text-anchor="middle" fill="#f1e4cc">{t}</text>')
tag(X0+70,Y0+300,'門：往前廳'); tag(X0+416,Y0+H+170,'門：往儲藏室')
arrow=lambda d:o.append(f'<path d="{d}" fill="none" stroke="#e46a9a" stroke-width="4" stroke-dasharray="11 7" marker-end="url(#m)"/>')
arrow(f'M{X0+416} {Y0+350}L{X0+416} {Y0+H+60}')
arrow(f'M{X0-10} {Y0+350}L{X0+680} {Y0+350}L{X0+680} {Y0+400}')
LY=Y0+H+240; R(0,LY,TW,240,'#181411')
num(34,LY+30,'1'); o.append(f'<text x="58" y="{LY+37}" font-size="21" fill="#f1e4cc">～</text>'); num(98,LY+30,'12')
o.append(f'<text x="124" y="{LY+37}" font-size="20" fill="#f1e4cc">搜索點（12 個）　沒編號的是裝飾　粉紅虛線是主要動線</text>')
sw=[(WALLC,'牆：深鼠尾草綠＋胡桃木護牆板'),(FL1,'地板：深蜂蜜色人字拼木'),(WAL,'家具：深胡桃木＋黃銅'),(LEA,'皮革：焦糖棕（不用紅）'),(GREEN,'布料：墨綠絨布'),(IV,'點綴：象牙白紙張、字畫')]
for i,(c,t) in enumerate(sw):
    x=18+i%2*500; y=LY+64+i//2*52; R(x,y,46,34,c,'#000',1,4); o.append(f'<text x="{x+58}" y="{y+24}" font-size="19" fill="#f1e4cc">{t}</text>')
TH=LY+240
sv=f'<svg xmlns="http://www.w3.org/2000/svg" width="{TH*2}" height="{TH*2}" viewBox="0 0 {TH} {TH}" font-family="PingFang TC, sans-serif" font-weight="600"><defs><marker id="m" markerUnits="userSpaceOnUse" markerWidth="20" markerHeight="20" refX="12" refY="9" orient="auto"><path d="M0 0L18 9L0 18z" fill="#e46a9a"/></marker></defs><rect width="{TH}" height="{TH}" fill="#181411"/><g transform="translate({(TH-TW)//2},0)">{"".join(o)}</g></svg>'
open(SP+'plan1.svg','w',encoding='utf8').write(sv)
