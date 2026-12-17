# 主角換成王琪琪：站姿四方向＋走路 6 格（建置腳本/hero/compose_walk.py 合成：上半身固定，只換腳，髮尾延遲）
# 走路一格的長短照移動距離算：踏地停久一點（26px），下沉、經過短一點（20、22px）；上下起伏 0、下 1、上 1。
import json as _j
_piv=_j.load(open(B+'角色測試/成品/琪琪_pivot.json'))
_img={'hero-'+k:base64.b64encode(open(B+'角色測試/成品/琪琪-%s.png'%k,'rb').read()).decode() for k in _piv}
rep('const lvImg={};','Object.assign(lvData,'+_j.dumps(_img)+');\nconst lvImg={};')
rep('const heroPivot={"down": 35, "right": 40, "up": 35, "left": 20};','const heroPivot='+_j.dumps(_piv)+';\n'
    'const HERO_LEN=[26,20,22,26,20,22],HERO_BOB=[0,1,-1,0,1,-1],HERO_CYCLE=HERO_LEN.reduce((a,b)=>a+b);\n'
    'const heroFrame=w=>{let t=w%HERO_CYCLE;for(let i=0;i<6;i++){if(t<HERO_LEN[i])return i;t-=HERO_LEN[i];}return 0;};')
rep('''  const d=heroPivot[a.facing]===undefined?"down":a.facing,im=lvImg["hero-"+d];''',
    '''  const f=heroPivot[a.facing]===undefined?"down":a.facing,k=a.walk?heroFrame(a.walk):-1,d=k<0?f:f+"-"+k,im=lvImg["hero-"+d];''')
rep('''  ctx.drawImage(im,x-heroPivot[d],y-im.height);return;''','''  ctx.drawImage(im,x-heroPivot[d],y-im.height+(k<0?0:HERO_BOB[k]));return;''')
rep('''  if(stuck||fits(p.x+dx*s,p.y))p.x+=dx*s;
  if(stuck||fits(p.x,p.y+dy*s))p.y+=dy*s;
 }''','''  const ox=p.x,oy=p.y;
  if(stuck||fits(p.x+dx*s,p.y))p.x+=dx*s;
  if(stuck||fits(p.x,p.y+dy*s))p.y+=dy*s;
  const moved=Math.hypot(p.x-ox,p.y-oy);p.walk=moved>0?(p.walk||.01)+moved:0;
 }else state.player.walk=0;''')
