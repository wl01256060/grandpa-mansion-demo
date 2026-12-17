import sys; sys.dont_write_bytecode=True; B=__import__('os').path.abspath(__file__).split('/建置腳本/')[0]+'/'; SP=__import__('os').path.abspath(__file__).split('/建置腳本/')[0]+'/'+'建置腳本/'
sys.path.insert(0,B+'grandpa-art/scripts'); import asset as A
m=[[tuple(p[:3]) for p in r] for r in A.load(B+'家具生成/原圖/lv-marble.png')]; print(len(m[0]),len(m))
m=A.steps(A.soft([r[4:-4] for r in m[4:-4]],216,186),.025,8); A.save(B+'家具生成/成品/lv-marble.png',m)
bg=(176,130,94); vs=[A.load(B+'家具生成/成品/%s.png'%k) for k in sys.argv[1:]]; H=max(map(len,vs))+10; rows=[]
for y in range(H):
    r=[bg]*8
    for v in vs:
        o=H-5-len(v); r+=[A.blend(p if len(p)==4 else tuple(p)+(255,),bg)[:3] for p in (v[y-o] if 0<=y-o<len(v) else [(0,0,0,0)]*len(v[0]))]+[bg]*8
    rows.append(r)
A.save(SP+'liv/sheet.png',rows,2)
