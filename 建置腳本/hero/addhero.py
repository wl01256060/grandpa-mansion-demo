# 主角換成王琪琪：站姿四方向＋走路 10 格（照使用者給的走路參考生成分格表：cut_sheet.py 切格、pack_walk.py 打包；朝左＝朝右鏡射）
# 身體上下起伏已在影格裡（同一縮放比例、腳底對齊），程式不再另外加。每走 HERO_STEP px 換一格（16px ≈ 每秒 17 格；24 使用者覺得太慢）。
# 舊版：v2（w1/wp/w2 四拍）在 角色測試/成品/走路v2/，v3 合成版在 走路v3合成/。
import json as _j
_piv=_j.load(open(B+'角色測試/成品/琪琪_pivot.json'))
_img={'hero-'+k:base64.b64encode(open(B+'角色測試/成品/琪琪-%s.png'%k,'rb').read()).decode() for k in _piv}
rep('const lvImg={};','Object.assign(lvData,'+_j.dumps(_img)+');\nconst lvImg={};')
rep('const heroPivot={"down": 35, "right": 40, "up": 35, "left": 20};','const heroPivot='+_j.dumps(_piv)+';\nconst HERO_FRAMES=10,HERO_STEP=16;')
rep('''  const d=heroPivot[a.facing]===undefined?"down":a.facing,im=lvImg["hero-"+d];''',
    '''  const f=heroPivot[a.facing]===undefined?"down":a.facing,d=a.walk?f+"-"+(Math.floor(a.walk/HERO_STEP)%HERO_FRAMES):f,im=lvImg["hero-"+d];''')
rep('''  if(stuck||fits(p.x+dx*s,p.y))p.x+=dx*s;
  if(stuck||fits(p.x,p.y+dy*s))p.y+=dy*s;
 }''','''  const ox=p.x,oy=p.y;
  if(stuck||fits(p.x+dx*s,p.y))p.x+=dx*s;
  if(stuck||fits(p.x,p.y+dy*s))p.y+=dy*s;
  const moved=Math.hypot(p.x-ox,p.y-oy);p.walk=moved>0?(p.walk||.01)+moved:0;
 }else state.player.walk=0;''')
