import base64,random
B=__import__('os').path.abspath(__file__).split('/建置腳本/')[0]+'/'; SP=__import__('os').path.abspath(__file__).split('/建置腳本/')[0]+'/'+'建置腳本/store/'
W,H=960,448; X0,Y0=24,232; TW=W+48
WALLC,LOWER,TRIM,FL='#8fa0a3','#9c978b','#6b625a','#b9b3a5'
WOOD,KRAFT,METAL,CREAM,CAMPHOR,DK='#a8825a','#c49a62','#6f7d6a','#e8e2d2','#8f6239','#4a4540'
o=[]
R=lambda x,y,w,h,f,st='none',sw=0,rx=0,op=1:o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{st}" stroke-width="{sw}" fill-opacity="{op}"/>')
R(0,0,TW,1300,'#181411')
# 磨石子地板：灰米色＋碎石點
R(X0,Y0,W,H,FL); random.seed(3)
for _ in range(900):
    c=random.choice(['#8d877a','#d9d3c4','#a39c8d','#cfc8b6','#7d8a86'])
    R(X0+random.random()*W,Y0+random.random()*H,random.choice([3,4,5]),random.choice([3,4]),c)
for x in range(X0,X0+W,128): o.append(f'<line x1="{x}" y1="{Y0}" x2="{x}" y2="{Y0+H}" stroke="#8a8476" stroke-width="2"/>')
# 背牆：褪色灰藍油漆、下半水泥護牆；左上角是門（往前廳走廊）
R(X0,Y0-224,W,224,WALLC); R(X0,Y0-224,W,20,TRIM); R(X0,Y0-90,W,90,LOWER); R(X0,Y0-92,W,6,TRIM)
for (x,y,w,h) in ((330,-200,40,24),): R(X0+x,Y0+y,w,h,'#a9b6b6',op=.8,rx=8)   # 油漆剝落
R(X0,Y0-224,192,224,FL); R(X0,Y0-224,192,224,'#000',op=.12)
# 前牆、側牆（前牆只畫牆頂）
R(0,Y0+H,TW,24,TRIM); R(0,Y0-224,24,H+248,TRIM); R(TW-24,Y0-224,24,H+248,TRIM)
def num(x,y,n): o.append(f'<circle cx="{x}" cy="{y}" r="13" fill="#b3325e" stroke="#fff" stroke-width="2"/><text x="{x}" y="{y+6}" font-size="16" text-anchor="middle" fill="#fff">{n}</text>')
def box(x,feet,w,h,lines,fill,dark,k):
    X,Y=X0+x,Y0+feet-h
    R(X,Y,w,h,fill,'#1f150f',2.5,5,.96)
    for i,t in enumerate(lines): o.append(f'<text x="{X+w/2}" y="{Y+h/2+5+(i-(len(lines)-1)/2)*18}" font-size="{15 if w>70 else 13}" text-anchor="middle" fill="{"#fff6e2" if dark else "#2a1d16"}">{t}</text>')
    if k: num(X+w-4,Y+4,k)
GOLD,JADE,SHEET='#c9a65a','#8fb39a','#ece7db'
L=[ # 牆上裝飾
 (650,-112,56,62,['老式','壁燈'],'#f3e3b0',0,0),(722,-170,110,76,['舊油畫','（蓋布）'],SHEET,0,0),
 # 背牆
 (210,20,170,196,['博古架','古董瓷器、玉器'],WOOD,1,1),(392,20,104,150,['首飾櫃','多格小抽屜'],CAMPHOR,1,2),
 (508,20,124,120,['老式錢櫃','銅鎖'],DK,1,3),(716,20,120,104,['藍圖櫃','寬扁抽屜'],METAL,1,4),(848,20,100,170,['鐵製層架','沒拆的禮盒'],METAL,1,5),
 # 中間
 (24,300,150,110,['畫框堆','木條包裝、靠牆'],KRAFT,0,7),(268,290,190,116,['蓋防塵布的','舊太師椅組'],SHEET,0,6),(660,280,130,130,['建案模型','玻璃罩'],'#cfe0e2',0,8),
 # 前排
 (80,440,140,80,['樟木箱'],CAMPHOR,1,9),(330,440,110,78,['藤編','行李籃'],'#cbb07a',0,10),
 (560,440,150,96,['收納紙箱堆','「錄影帶」「過年」'],KRAFT,0,11),(862,440,52,110,['黃銅','手杖筒'],GOLD,0,12)]
for t in L: box(*t)
pl='data:image/png;base64,'+base64.b64encode(open(B+'grandpa-art/approved/jiahao-down.png','rb').read()).decode()
o.append(f'<image x="{X0+540-35}" y="{Y0+345-150}" width="70" height="150" href="{pl}" style="image-rendering:pixelated"/>')
def tag(x,y,t):
    L_=len(t)*15+14; o.append(f'<rect x="{x-L_/2}" y="{y-13}" width="{L_}" height="25" rx="5" fill="#181411" fill-opacity=".85"/><text x="{x}" y="{y+6}" font-size="15" text-anchor="middle" fill="#f1e4cc">{t}</text>')
tag(X0+96,Y0-150,'門：往前廳走廊')
arrow=lambda d:o.append(f'<path d="{d}" fill="none" stroke="#e46a9a" stroke-width="4" stroke-dasharray="11 7" marker-end="url(#m)"/>')
arrow(f'M{X0+96} {Y0-110}L{X0+96} {Y0+120}L{X0+600} {Y0+120}L{X0+600} {Y0+200}')
arrow(f'M{X0+96} {Y0+120}L{X0+200} {Y0+120}L{X0+200} {Y0+340}L{X0+900} {Y0+340}')
LY=Y0+H+60
num(34,LY+30,'1'); o.append(f'<text x="58" y="{LY+37}" font-size="21" fill="#f1e4cc">～</text>'); num(98,LY+30,'12')
o.append(f'<text x="124" y="{LY+37}" font-size="20" fill="#f1e4cc">搜索點（12 個）　沒編號的是裝飾　粉紅虛線是主要動線</text>')
sw=[(WALLC,'牆：灰藍水泥漆＋木踢腳（略舊）'),(FL,'地板：舊磨石子'),(WOOD,'古董家具：舊柚木、樟木'),(KRAFT,'紙箱、畫框包裝：牛皮紙色'),('#c9a65a','點綴：黃銅、玉綠、青花瓷'),('#ece7db','防塵布：米白')]
for i,(c,t) in enumerate(sw):
    x=18+i%2*500; y=LY+64+i//2*52; R(x,y,46,34,c,'#000',1,4); o.append(f'<text x="{x+58}" y="{y+24}" font-size="19" fill="#f1e4cc">{t}</text>')
TH=LY+230
sv=f'<svg xmlns="http://www.w3.org/2000/svg" width="{TH*2}" height="{TH*2}" viewBox="0 0 {TH} {TH}" font-family="PingFang TC, sans-serif" font-weight="600"><defs><marker id="m" markerUnits="userSpaceOnUse" markerWidth="20" markerHeight="20" refX="12" refY="9" orient="auto"><path d="M0 0L18 9L0 18z" fill="#e46a9a"/></marker></defs><rect width="{TH}" height="{TH}" fill="#181411"/><g transform="translate({(TH-TW)//2},0)">{"".join(o)}</g></svg>'
open(SP+'plan1.svg','w',encoding='utf8').write(sv)
