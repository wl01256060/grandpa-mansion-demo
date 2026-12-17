# 主角換成王琪琪：站姿四方向＋走路 4 拍（-w1 左腳、-wp 併腳、-w2 右腳；朝左＝朝右鏡射；頭髮飄動畫在影格裡）
# （v3 合成版「上半身固定只換腳」使用者覺得腳像斷掉，已退回這版；v3 備份在 角色測試/成品/走路v3合成/）
import json as _j
_piv=_j.load(open(B+'角色測試/成品/琪琪_pivot.json'))
_img={'hero-'+k:base64.b64encode(open(B+'角色測試/成品/琪琪-%s.png'%k,'rb').read()).decode() for k in _piv}
rep('const lvImg={};','Object.assign(lvData,'+_j.dumps(_img)+');\nconst lvImg={};')
rep('const heroPivot={"down": 35, "right": 40, "up": 35, "left": 20};','const heroPivot='+_j.dumps(_piv)+';\n'
    '// 走路 4 拍：左腳、併腳（wp，身體最高，往上 2px）、右腳、併腳\n'
    'const heroWalk={down:["-w1","-wp","-w2","-wp"],up:["-w1","-wp","-w2","-wp"],left:["-w1","-wp","-w2","-wp"],right:["-w1","-wp","-w2","-wp"]},HERO_STEP=34;')
rep('''  const d=heroPivot[a.facing]===undefined?"down":a.facing,im=lvImg["hero-"+d];''',
    '''  const f=heroPivot[a.facing]===undefined?"down":a.facing,w=heroWalk[f],d=f+(a.walk?w[Math.floor(a.walk/HERO_STEP)%w.length]:""),im=lvImg["hero-"+d];''')
rep('''  ctx.drawImage(im,x-heroPivot[d],y-im.height);return;''','''  ctx.drawImage(im,x-heroPivot[d],y-im.height-(d.endsWith("-wp")?2:0));return;''')
rep('''  if(stuck||fits(p.x+dx*s,p.y))p.x+=dx*s;
  if(stuck||fits(p.x,p.y+dy*s))p.y+=dy*s;
 }''','''  const ox=p.x,oy=p.y;
  if(stuck||fits(p.x+dx*s,p.y))p.x+=dx*s;
  if(stuck||fits(p.x,p.y+dy*s))p.y+=dy*s;
  const moved=Math.hypot(p.x-ox,p.y-oy);p.walk=moved>0?(p.walk||HERO_STEP*.5)+moved:0;
 }else state.player.walk=0;''')
