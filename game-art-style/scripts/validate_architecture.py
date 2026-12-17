"""Check a native rear-wall/floor assembly; visual seam approval remains manual."""
import argparse,json,hashlib
from pathlib import Path
from PIL import Image
S=json.loads((Path(__file__).resolve().parents[1]/'references/scale.json').read_text())
def check(manifest,output):
 p=Path(manifest); d=json.loads(p.read_text()); t=S['grid'][0]; h=S['wall_height']; errors=[]; records=[]
 def load(name,size):
  f=p.parent/name; im=Image.open(f).convert('RGBA'); records.append({'path':str(f.resolve()),'sha256':hashlib.sha256(f.read_bytes()).hexdigest()})
  if im.size!=size or im.getchannel('A').getextrema()!=(255,255):errors.append(name+' dimensions or opacity')
  return im
 walls=[load(n,(t,h)) for n in d['walls']]; tiles=d['floor_period']; rows=len(tiles); cols=len(tiles[0]); assert rows and cols and all(len(r)==cols for r in tiles) and walls
 floor=[[load(n,(t,t)) for n in r] for r in tiles]; width=t*cols*len(walls)*2; out=Image.new('RGBA',(width,h+rows*t*2))
 for x in range(width//t):out.paste(walls[x%len(walls)],(x*t,0))
 for y in range(rows*2):
  for x in range(width//t):out.paste(floor[y%rows][x%cols],(x*t,h+y*t))
 if out.getchannel('A').getextrema()!=(255,255):errors.append('gap in assembly')
 out.save(output);return {'status':'FAIL' if errors else 'REVIEW','geometry_status':'FAIL' if errors else 'PASS','errors':errors,'contact_y':h,'floor_period':[cols,rows],'inputs':records,'preview':str(output),'corners_sidewalls_doors':'NOT TESTED','visual_seams':'REVIEW'}
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('manifest');a.add_argument('preview');a.add_argument('report');v=a.parse_args();r=check(v.manifest,v.preview);Path(v.report).write_text(json.dumps(r,indent=2));raise SystemExit(2 if r['status']=='FAIL' else 0)
