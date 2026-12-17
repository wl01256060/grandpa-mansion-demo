import base64
B=__import__('os').path.abspath(__file__).split('/建置腳本/')[0]+'/'; SP=__import__('os').path.abspath(__file__).split('/建置腳本/')[0]+'/'+'建置腳本/kit/'
W,H=1024,448; X0,Y0=24,224+8; TW=W+48
WALLC,TILE,TILE2,FL1,FL2='#f3ead8','#fbf8f1','#d9d3c6','#eee6d6','#b9c4b0'
SAGE,SAGE2,MAR,WOOD,BRASS,COP,DK='#8fa58a','#6f8669','#ece8e0','#a87b52','#c9a65a','#c8875a','#43464c'
o=[]
R=lambda x,y,w,h,f,st='none',sw=0,rx=0,op=1:o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{st}" stroke-width="{sw}" fill-opacity="{op}"/>')
R(0,0,TW,1200,'#181411')
# 地板：棋盤格
for j in range(7):
    for i in range(16): R(X0+i*64,Y0+j*64,64,64,FL1 if (i+j)%2==0 else FL2)
# 右門（往前廳）、上門（往客廳）
for j in range(2,5): R(X0+W,Y0+j*64,24,64,FL1 if j%2 else FL2)
# 背牆：上半奶油色、下半白色地鐵磚
R(X0,Y0-224,W,224,WALLC); R(X0,Y0-224,W,20,WOOD)
for y in range(Y0-104,Y0,12):
    for x in range(X0+((y//12)%2)*16,X0+W,32): R(x,y,32,12,TILE,'#d9d3c6',1)
R(X0,Y0-8,W,8,'#d8cfbd')
R(X0+384,Y0-224,192,224,'#181411'); 
for j in range(4): R(X0+384,Y0-224+j*56,192,56,FL1 if j%2 else FL2)
# 前牆
R(0,Y0+H,TW,224,WALLC); R(0,Y0+H,TW,20,WOOD)
for y in range(Y0+H+120,Y0+H+224,12):
    for x in range(((y//12)%2)*16,TW,32): R(x,y,32,12,TILE,'#d9d3c6',1)
for wx in (150,670):
    R(X0+wx,Y0+H+44,200,120,'#bcd8dc','#2a1d16',2.5,4); R(X0+wx-8,Y0+H+160,216,14,MAR,'#2a1d16',2)
    for k in range(3): R(X0+wx+16+k*64,Y0+H+142,34,20,'#7fa36b','#2a1d16',1.5,3)
    o.append(f'<text x="{X0+wx+100}" y="{Y0+H+100}" font-size="17" text-anchor="middle" fill="#3a2a20">窗（窗台放香草盆）</text>')
# 側牆
R(0,Y0-224,24,H+224,WOOD); R(TW-24,Y0-224,24,128+224,WOOD); R(TW-24,Y0+320,24,H-320,WOOD)
def num(x,y,n): o.append(f'<circle cx="{x}" cy="{y}" r="13" fill="#b3325e" stroke="#fff" stroke-width="2"/><text x="{x}" y="{y+6}" font-size="16" text-anchor="middle" fill="#fff">{n}</text>')
def box(x,feet,w,h,lines,fill,dark,k):
    X,Y=X0+x,Y0+feet-h
    R(X,Y,w,h,fill,'#2a1d16',2.5,5,.96)
    for i,t in enumerate(lines): o.append(f'<text x="{X+w/2}" y="{Y+h/2+5+(i-(len(lines)-1)/2)*18}" font-size="{15 if w>70 else 13}" text-anchor="middle" fill="{"#fff6e2" if dark else "#3a2a20"}">{t}</text>')
    if k: num(X+w-4,Y+4,k)
L=[ # x, 腳底, 寬, 高, 文字, 色, 深字, 搜索編號
(620,-110,104,84,['銅製抽油煙機'],COP,1,0),(736,-112,100,50,['香料架'],WOOD,1,0),
 (8,20,100,180,['雙門','復古冰箱'],'#e9e4d8',0,1),(114,20,82,184,['食物','儲藏櫃'],SAGE,1,2),(202,20,170,96,['水槽流理台'],SAGE,1,3),
 (588,20,140,100,['爐台','＋烤箱'],SAGE,1,4),(734,20,108,96,['流理台','＋電鍋'],SAGE,1,5),(848,20,168,180,['玻璃門','碗盤櫃'],SAGE,1,6),
 (362,232,280,112,['中島','（大理石檯面）'],SAGE,1,7),(388,290,48,58,['高腳椅'],WOOD,1,0),(476,290,48,58,['高腳椅'],WOOD,1,0),(564,290,48,58,['高腳椅'],WOOD,1,0),
 (72,300,140,104,['早餐圓桌'],WOOD,1,8),(116,236,56,86,['椅'],WOOD,1,0),(116,352,56,70,['椅（背面）'],WOOD,1,0),
 (24,126,62,50,['菜籃'],'#d6b47a',0,0),(276,128,56,62,['米缸'],'#e3d9c3',0,9),
 (756,404,110,90,['茶車','（熱水瓶）'],BRASS,0,10),(640,440,96,58,['回收桶'],'#9aa7a0',0,11),(900,440,72,82,['熱水','飲水機'],'#e9e4d8',0,12)]
for t in L: box(*t)
pl='data:image/png;base64,'+base64.b64encode(open(B+'grandpa-art/approved/jiahao-down.png','rb').read()).decode()
o.append(f'<image x="{X0+700-35}" y="{Y0+300-150}" width="70" height="150" href="{pl}" style="image-rendering:pixelated"/>')
def tag(x,y,t):
    L_=len(t)*15+14; o.append(f'<rect x="{x-L_/2}" y="{y-13}" width="{L_}" height="25" rx="5" fill="#181411" fill-opacity=".85"/><text x="{x}" y="{y+6}" font-size="15" text-anchor="middle" fill="#f1e4cc">{t}</text>')
tag(X0+480,Y0-150,'門：往客廳'); tag(X0+W-50,Y0+224,'門：往前廳')
arrow=lambda d:o.append(f'<path d="{d}" fill="none" stroke="#b3325e" stroke-width="4" stroke-dasharray="11 7" marker-end="url(#m)"/>')
arrow(f'M{X0+480} {Y0-40}L{X0+480} {Y0+80}L{X0+300} {Y0+80}L{X0+300} {Y0+390}L{X0+560} {Y0+400}')
arrow(f'M{X0+480} {Y0+80}L{X0+760} {Y0+80}L{X0+760} {Y0+200}L{TW-4} {Y0+210}')
# 圖例
LY=Y0+H+240; R(0,LY,TW,230,'#181411')
num(34,LY+30,'1'); o.append(f'<text x="58" y="{LY+37}" font-size="21" fill="#f1e4cc">～</text>'); num(98,LY+30,'12')
o.append(f'<text x="124" y="{LY+37}" font-size="20" fill="#f1e4cc">搜索點（12 個）　沒編號的是裝飾　粉紅虛線是主要動線</text>')
sw=[(WALLC,'牆：奶油白＋白色地鐵磚'),(FL2,'地板：米白／淡鼠尾草綠棋盤格'),(SAGE,'櫥櫃：鼠尾草綠＋黃銅把手'),(MAR,'檯面：白色大理石'),(WOOD,'木頭：淺蜂蜜木'),(COP,'點綴：銅鍋、銅抽油煙機（小面積）')]
for i,(c,t) in enumerate(sw):
    x=18+i%2*530; y=LY+64+i//2*52; R(x,y,46,34,c,'#000',1,4); o.append(f'<text x="{x+58}" y="{y+24}" font-size="19" fill="#f1e4cc">{t}</text>')
TH=LY+230
sv=f'<svg xmlns="http://www.w3.org/2000/svg" width="{TW*2}" height="{TW*2}" viewBox="0 0 {TW} {TW}" font-family="PingFang TC, sans-serif" font-weight="600"><defs><marker id="m" markerUnits="userSpaceOnUse" markerWidth="20" markerHeight="20" refX="12" refY="9" orient="auto"><path d="M0 0L18 9L0 18z" fill="#b3325e"/></marker></defs><g transform="translate(0,{(TW-TH)//2})">{"".join(o)}</g></svg>'
open(SP+'plan1.svg','w',encoding='utf8').write(sv)
