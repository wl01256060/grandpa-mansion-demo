# 由 addkit.py exec（在 addfull 之後）：工具列加上直接傳送到四個房間的按鈕（2026-12-19 使用者要求）
rep('<button id="fullscreen" aria-pressed="false">全螢幕</button></div>',
    '<button id="fullscreen" aria-pressed="false">全螢幕</button></div><div class="toolbar-rooms" style="display:flex;gap:10px;flex-wrap:wrap;align-items:center;padding:0 10px 12px"><span style="opacity:.7;font-size:13px;margin-right:4px">直接前往</span><button id="go-living">客廳</button><button id="go-kitchen">廚房</button><button id="go-study">書房</button><button id="go-storage">儲藏室</button></div>')
rep('addEventListener("resize",()=>{if(isFull())fitScene();});',
    'addEventListener("resize",()=>{if(isFull())fitScene();});\nfor(const [k,p] of [["living",livingStart],["kitchen",kitchenStart],["study",studyStart],["storage",storageStart]])$("go-"+k).addEventListener("click",()=>{const pl=state.player;pl.x=p.x;pl.y=p.y;pl.facing="down";pl.walk=0;if(state.overview){state.overview=false;button("overview",false);}scene.focus();});')
