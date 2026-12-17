# 由 addkit.py 在寫檔前 exec：s、rep 都已存在
# 全螢幕：工具列的「全螢幕」按鈕把遊戲畫面撐滿整個螢幕（Esc 或再按一次離開）。
# 瀏覽器不讓切系統全螢幕時（例如內嵌的預覽視窗），改成鋪滿整個瀏覽器視窗。
# 全螢幕時畫布改成螢幕大小，仍是原尺寸 1×，看得到更大範圍；離開時還原 1088×688。
rep('<button id="collision" aria-pressed="false">碰撞框</button></div>',
    '<button id="collision" aria-pressed="false">碰撞框</button><button id="fullscreen" aria-pressed="false">全螢幕</button></div>')
rep('@media(max-width:850px)',
    '.stage:fullscreen,.stage.full{display:flex;flex-direction:column;width:100vw;height:100vh;border:0;border-radius:0;background:#161210}'
    '.stage.full{position:fixed;inset:0;z-index:50}'
    '.stage:fullscreen .viewport,.stage.full .viewport{flex:1;min-height:0;overflow:hidden}'
    '.stage:fullscreen .scene,.stage.full .scene{width:100%;height:100%;max-width:none}'
    '.stage:fullscreen .controls,.stage:fullscreen #edit-controls,.stage.full .controls,.stage.full #edit-controls{display:none}\n@media(max-width:850px)')
rep('$("native").onclick=()=>view(false,true);', '''$("native").onclick=()=>view(false,true);
const stageEl=document.querySelector(".stage");
const isFull=()=>document.fullscreenElement===stageEl||stageEl.classList.contains("full");
function fitScene(){
 const full=isFull(),v=$("viewport");
 if(full){scene.width=v.clientWidth;scene.height=v.clientHeight;}else{scene.width=1088;scene.height=688;}
 ctx.imageSmoothingEnabled=false;button("fullscreen",full);$("fullscreen").textContent=full?"離開全螢幕":"全螢幕";
}
function fakeFull(on){stageEl.classList.toggle("full",on);fitScene();scene.focus();}
$("fullscreen").onclick=()=>{
 if(document.fullscreenElement){document.exitFullscreen();return;}
 if(stageEl.classList.contains("full")){fakeFull(false);return;}
 if(stageEl.requestFullscreen)stageEl.requestFullscreen().catch(()=>fakeFull(true));else fakeFull(true);
 scene.focus();
};
addEventListener("keydown",e=>{if(e.key==="Escape"&&stageEl.classList.contains("full"))fakeFull(false);});
document.addEventListener("fullscreenchange",()=>{fitScene();scene.focus();});
addEventListener("resize",()=>{if(isFull())fitScene();});''')
