# 由 addkit.py 在 addspread 之前 exec：s、rep、B 都已存在
# 病房左下角的大盆栽（plant，140px 寬）會擋住律師，換成小的玉樹盆栽 b2-smallplant（2026-12-19 使用者要求）
import base64
rep(' ["plant",2,318,44,288,56,30],','')
rep('const lvData={','const lvData={"b2-smallplant": "%s", '%base64.b64encode(open(B+'家具生成/成品/b2-smallplant.png','rb').read()).decode())
rep('const storageStart=','lvSprites.push({id:"b2-smallplant",x:bedroom.x+14,feet:bedroom.y+318,hit:{x:bedroom.x+20,y:bedroom.y+290,w:50,h:28}});\nconst storageStart=')
# 病房牆上的家族照 portrait 換成風景油畫 b2-painting（110×68，置中在原位置；2026-12-19 使用者要求：換成畫，不要家族照）
rep('const lvData={','const lvData={"b2-painting": "%s", '%base64.b64encode(open(B+'家具生成/成品/b2-painting.png','rb').read()).decode())
rep('sprite(g,"portrait",x+164,back+52);','g.drawImage(lvImg["b2-painting"],x+150,back+52);')
