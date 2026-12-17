import tempfile,json
from pathlib import Path
from PIL import Image
from validate_dimensions import check as dim
from validate_alpha import check as alpha
from analyze_pixel_style import analyze
from validate_tiles import check as tile
from build_atlas import build
from assemble_scene import assemble
with tempfile.TemporaryDirectory() as tmp:
    t=Path(tmp); p=t/'sprite.png'; im=Image.new('RGBA',(12,12)); im.paste((20,40,60,255),(2,3,8,10));im.save(p)
    assert dim(p,[6,7])['status']=='PASS' and dim(p,[5,7])['status']=='FAIL'
    assert alpha(p)['status']=='PASS'; im.putpixel((0,0),(1,2,3,128));im.save(t/'bad.png'); assert alpha(t/'bad.png')['status']=='FAIL'
    assert analyze(p)['visible_pixels']==42 and analyze(p)['groups']==1
    Image.new('RGBA',(64,64),(10,20,30,255)).save(t/'tile.png'); assert tile(t/'tile.png',t/'repeat.png')['horizontal_mean_rgb_jump']==0
    item={'id':'a','path':str(p),'approval':'CANDIDATE'}
    try:build([item],t/'atlas.png');raise AssertionError('candidate accepted')
    except ValueError:pass
    item['approval']='APPROVED'; assert build([item],t/'atlas.png')['status']=='PASS'
    assert assemble({'canvas':[20,20],'objects':[{'path':str(p),'xy':[2,2]}]},t/'room.png')['status']=='PASS'
    assert Image.open(t/'room.png').getpixel((4,5))==(20,40,60,255)
    try:assemble({'canvas':[20,20],'objects':[{'path':str(p),'xy':[2,2],'scale':2}]},t/'badroom.png');raise AssertionError('scale accepted')
    except ValueError:pass
print('PASS: six modules; dimension negative, partial alpha negative, known pixel group, tile seam, candidate rejection, atlas roundtrip, native assembly, scale rejection')
