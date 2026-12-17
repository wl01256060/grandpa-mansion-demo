exec(open('layout.py',encoding='utf8').read().split("if __name__")[0])
exec(open('layout.py',encoding='utf8').read().split("n3=layout3()")[0].split("if __name__")[1].split('\n',2)[2] if False else '')
def layout4(top=880,bot=544):
    c=1824
    return dict(rooms={'病房':A(1440,1024,768,320),'前廳':A(c-top-128,1376,2*top+256,256),'客廳':A(352,896,1024,448),'書房':A(2272,896,960,448),
        '廚房':A(352,1856,1024,448),'儲藏室':A(2272,1856,960,448),'入口':A(1632,1856,384,256)},
        pas=[A(1696,1344,256,32),A(c-top-96,1344,192,32),A(c+top-96,1344,192,32),A(c-bot-96,1632,192,224),A(c+bot-96,1632,192,224),A(1632,1632,384,224)])
L=layout4()
COL={'病房':('#7a6250','#c9b29a'),'客廳':('#c49a64','#efe1c4'),'廚房':('#bcc8b2','#f1e7d2'),'書房':('#8a6544','#62806b'),'儲藏室':('#9a9384','#cfc6b3'),'前廳':('#b08a5f','#e6d6b8'),'入口':('#a07c55','#e6d6b8')}
X0,Y0,X1,Y1=300,700,3300,2420
o=[f'<rect x="{X0}" y="{Y0}" width="{X1-X0}" height="{Y1-Y0+520}" fill="#181411"/>']
R=lambda x,y,w,h,f,st='none',sw=0,op=1,rx=0:o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{st}" stroke-width="{sw}" fill-opacity="{op}"/>')
Tx=lambda x,y,t,s=44,c='#2a1d16',w=700:o.append(f'<text x="{x}" y="{y}" font-size="{s}" font-weight="{w}" text-anchor="middle" fill="{c}">{t}</text>')
for k,(x,y,w,h) in L['rooms'].items():
    fl,wl=COL[k]
    if k not in('前廳','入口'): R(x,y-224,w,224,wl,'#2a1d16',4)    # 後牆
    R(x,y,w,h,fl,'#2a1d16',4)
for (x,y,w,h) in L['pas']: R(x,y,w,h,COL['前廳'][0])
# 房間格線
for k,(x,y,w,h) in L['rooms'].items():
    for gx in range(x+64,x+w,64): o.append(f'<line x1="{gx}" y1="{y}" x2="{gx}" y2="{y+h}" stroke="#000" stroke-opacity=".07" stroke-width="2"/>')
    for gy in range(y+64,y+h,64): o.append(f'<line x1="{x}" y1="{gy}" x2="{x+w}" y2="{gy}" stroke="#000" stroke-opacity=".07" stroke-width="2"/>')
names={'病房':'爺爺病房（送禮處・一次一人）','客廳':'客廳','廚房':'廚房','書房':'書房','儲藏室':'右下房間（待定）','前廳':'前廳走廊','入口':'豪宅入口'}
t4={'客廳':'5.4','廚房':'6.4','書房':'5.7','儲藏室':'6.8'}; old={'客廳':'5.7','廚房':'8.4','書房':'6.0','儲藏室':'9.1'}
for k,(x,y,w,h) in L['rooms'].items():
    c='#fff6e2' if k in('書房','病房') else '#2a1d16'
    Tx(x+w/2,(y+62 if k=='病房' else y+100 if k=='前廳' else y+h/2+(0 if k in t4 else 16)),names[k],50 if k in t4 else 38,c)
    if k in t4: Tx(x+w/2,y+h/2+64,f'到送禮點平均 {t4[k]} 秒（原 {old[k]} 秒）',34,c,600)
# 病房：床與 4 人起點
R(1470,1100,130,190,'#e8e2d6','#2a1d16',3,1,10); Tx(1535,1210,'床',30)
for i,(px,py) in enumerate(((1800,1250),(1880,1250),(1960,1250),(2040,1250))):
    o.append(f'<circle cx="{px}" cy="{py}" r="22" fill="#e46a9a" stroke="#fff" stroke-width="4"/>'); Tx(px,py+11,str(i+1),28,'#fff')
Tx(1920,1210,'開場：4 人站在床邊',30,'#fff6e2',600)
# 門標
for (x,y,w,h) in L['pas'][:5]:
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#f2c14e" stroke-width="6" stroke-dasharray="14 8"/>')
o.append(f'<circle cx="1824" cy="1360" r="20" fill="#3b2a20" stroke="#f2c14e" stroke-width="4"/>'); Tx(1824,1306,'律師',30,'#fff6e2')
# 動線
def arrow(d): o.append(f'<path d="{d}" fill="none" stroke="#e46a9a" stroke-width="9" stroke-dasharray="22 12" marker-end="url(#m)"/>')
arrow('M1824 1380 L1824 1500 L1040 1500 L1040 1300'); arrow('M1824 1500 L2608 1500 L2608 1300')
arrow('M1824 1500 L1280 1500 L1280 1880'); arrow('M1824 1500 L2368 1500 L2368 1880')

# 圖例
LY=Y1+40
items=['① 每天開場 4 人都在爺爺床邊，聽完台詞一起出門（只有開場可以多人同在病房）',
       '② 前廳改成一條橫向走廊：病房門在正中間，四間房的門都開在走廊上',
       '③ 上排門開在房間前方，下排門穿過後牆；上排門放遠一點來抵銷後牆的長度',
       '④ 四間平均距離差從約 3.4 秒縮到約 1 秒；搜索點最多的後牆區幾乎一樣（5.9～6.3 秒）',
       '⑤ 不設捷徑，換房間都要經過走廊（多走約 2 秒）；豪宅入口放在走廊正下方']
for i,t in enumerate(items): o.append(f'<text x="{X0+40}" y="{LY+60+i*72}" font-size="40" fill="#f1e4cc">{t}</text>')
H=Y1-Y0+520
sv=f'<svg xmlns="http://www.w3.org/2000/svg" width="{(X1-X0)}" height="{(X1-X0)}" viewBox="{X0} {Y0-(X1-X0-H)//2} {X1-X0} {X1-X0}" font-family="PingFang TC, sans-serif"><defs><marker id="m" markerUnits="userSpaceOnUse" markerWidth="44" markerHeight="44" refX="26" refY="20" orient="auto"><path d="M0 0L40 20L0 40z" fill="#e46a9a"/></marker></defs><rect x="{X0}" y="{Y0-(X1-X0-H)//2}" width="{X1-X0}" height="{X1-X0}" fill="#181411"/>{"".join(o)}</svg>'
open('map.svg','w',encoding='utf8').write(sv)
