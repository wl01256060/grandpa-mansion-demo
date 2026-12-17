from collections import deque
T=64
def A(x,y,w,h): return (x,y,w,h)
def layouts():
    cur=dict(rooms={'病房':A(1440,576,768,320),'前廳':A(1248,1120,1152,1184),'客廳':A(192,896,1024,448),'廚房':A(192,1792,1024,448),
        '書房':A(2432,896,960,448),'儲藏室':A(2432,1792,896,704),'入口':A(1632,2496,384,192)},
        pas=[A(1696,896,256,224),A(1216,1152,32,192),A(1216,1920,32,192),A(2400,1152,32,192),A(2400,1920,32,192),A(1632,2304,384,192),A(576,1344,192,448),A(2752,1344,192,448)],
        start=(1824,2096))
    L,R=320,2304   # 左側房間左緣、右側房間左緣
    new=dict(rooms={'病房':A(1440,576,768,320),'前廳':A(1376,1120,896,704),'客廳':A(L,896,1024,448),'廚房':A(L,1600,1024,448),
        '書房':A(R,896,960,448),'儲藏室':A(R,1600,960,448),'入口':A(1632,2016,384,192)},
        pas=[A(1696,896,256,224),A(1344,1152,32,192),A(1344,1600,32,192),A(2272,1152,32,192),A(2272,1600,32,192),A(1632,1824,384,192),A(L+384,1344,192,256),A(R+320,1344,192,256)],
        start=(1824,800))
    return cur,new
def bfs(lay,src):
    S=16; rects=list(lay['rooms'].values())+lay['pas']
    ok=lambda x,y:any(r[0]+4<=x<=r[0]+r[2]-4 and r[1]+4<=y<=r[1]+r[3]-4 for r in rects) or any(r[0]<=x<=r[0]+r[2] and r[1]<=y<=r[1]+r[3] for r in lay['pas'])
    s=(src[0]//S*S,src[1]//S*S); D={s:0}; q=deque([s])
    while q:
        p=q.popleft()
        for dx,dy in ((S,0),(-S,0),(0,S),(0,-S)):
            n=(p[0]+dx,p[1]+dy)
            if n not in D and ok(*n): D[n]=D[p]+S; q.append(n)
    return D
def report(lay,name):
    gift=(1769,688); D=bfs(lay,gift); out=[]
    for k in ('客廳','廚房','書房','儲藏室'):
        x,y,w,h=lay['rooms'][k]
        pts=[(x+w*a,y+h*b) for a in (.15,.5,.85) for b in (.15,.5,.85)]
        ds=sorted(min(d for (px,py),d in D.items() if abs(px-qx)<=16 and abs(py-qy)<=16) for qx,qy in pts)
        out.append((k,round(sum(ds)/len(ds)/282,1)))
    print(name,out)
    return dict(out)
if __name__=='__main__':
    c,n=layouts(); report(c,'現在'); report(n,'新版')

def layout3():
    return dict(rooms={'病房':A(1440,1024,768,320),'前廳':A(1120,1376,1408,256),'客廳':A(352,896,1024,448),'書房':A(2272,896,960,448),
        '廚房':A(352,1856,1024,448),'儲藏室':A(2272,1856,960,448),'入口':A(1632,1856,384,256)},
        pas=[A(1696,1344,256,32),A(1152,1344,192,32),A(2304,1344,192,32),A(1152,1632,192,224),A(2304,1632,192,224),A(1632,1632,384,224),
             A(576,1344,192,512),A(2752,1344,192,512)],start=(1824,1200))
def report2(lay,name,gift):
    D=bfs(lay,gift); out=[]
    for k in ('客廳','廚房','書房','儲藏室'):
        x,y,w,h=lay['rooms'][k]
        pts=[(x+w*a,y+h*b) for a in (.15,.5,.85) for b in (.15,.5,.85)]
        ds=[min(d for (px,py),d in D.items() if abs(px-qx)<=16 and abs(py-qy)<=16) for qx,qy in pts]
        back=[min(d for (px,py),d in D.items() if abs(px-qx)<=16 and abs(py-qy)<=16) for qx,qy in pts if qy<y+h*.3]
        out.append((k,round(sum(ds)/len(ds)/282,1),round(sum(back)/len(back)/282,1)))
    print(name,'(平均, 後牆)',out)
n3=layout3(); report2(n3,'第三版',(1769,1136))

def layout4(top=880,bot=544):
    c=1824
    return dict(rooms={'病房':A(1440,1024,768,320),'前廳':A(c-top-128,1376,2*top+256,256),'客廳':A(352,896,1024,448),'書房':A(2272,896,960,448),
        '廚房':A(352,1856,1024,448),'儲藏室':A(2272,1856,960,448),'入口':A(1632,1856,384,256)},
        pas=[A(1696,1344,256,32),A(c-top-96,1344,192,32),A(c+top-96,1344,192,32),A(c-bot-96,1632,192,224),A(c+bot-96,1632,192,224),A(1632,1632,384,224),
             A(576,1344,192,512),A(2752,1344,192,512)],start=(1824,1200))
for t,b in ((880,544),(800,544),(960,544)):
    report2(layout4(t,b),'第四版 top=%d bot=%d'%(t,b),(1769,1136))
