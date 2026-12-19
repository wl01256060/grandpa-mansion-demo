# 由 addkit.py exec：手上有道具時也能繼續搜索，新搜到的會換掉手上的（企劃書：背包 1 格、新道具會換掉手上）
# 2026-12-19 使用者要求。原本手上有東西就不能搜索。
rep('if(state.held){status("帶「"+state.held+"」到床右側送給爺爺。");return;}','')
rep('if(!candidates.length){status(ready()?"先到其他房間找一份禮物。":"靠近黃色標記再按 E 搜索。");return;}',
    'if(!candidates.length){status(state.held?"帶「"+state.held+"」到床右側送給爺爺，或靠近黃色標記搜索換一件。":ready()?"先到其他房間找一份禮物。":"靠近黃色標記再按 E 搜索。");return;}')
rep('const p=candidates[0];state.held=p.name;state.found.add(p);status("找到「"+p.name+"」。");',
    'const p=candidates[0];const old=state.held;state.held=p.name;state.found.add(p);status(old?"找到「"+p.name+"」，放下了「"+old+"」。":"找到「"+p.name+"」。");')
