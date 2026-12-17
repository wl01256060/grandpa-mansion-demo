import argparse,json,collections
from PIL import Image

def analyze(path):
    im=Image.open(path).convert('RGBA'); w,h=im.size; pix=im.load(); seen=set(); sizes=[]; colors=collections.Counter(); edges=[]
    for y in range(h):
        for x in range(w):
            c=pix[x,y];
            if not c[3]:continue
            colors[c]+=1
            for nx,ny in ((x+1,y),(x,y+1)):
                if nx<w and ny<h and pix[nx,ny][3]: edges.append(sum(abs(c[k]-pix[nx,ny][k]) for k in range(3))/3)
            if (x,y) in seen:continue
            q=[(x,y)];seen.add((x,y)); n=0
            while q:
                u,v=q.pop();n+=1
                for a,b in ((u-1,v),(u+1,v),(u,v-1),(u,v+1)):
                    if 0<=a<w and 0<=b<h and (a,b) not in seen and pix[a,b]==c:seen.add((a,b));q.append((a,b))
            sizes.append(n)
    total=sum(sizes);return dict(status='REVIEW',colors=len(colors),visible_pixels=total,groups=len(sizes),mean_group=round(total/max(1,len(sizes)),3),singleton_pixel_fraction=round(sizes.count(1)/max(1,total),4),mean_adjacent_rgb_difference=round(sum(edges)/max(1,len(edges)),3),top_colors=[[list(c),n] for c,n in colors.most_common(10)],note='Exact RGBA 4-connected statistics; not an art pass or material segmentation.')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('path');a=p.parse_args();print(json.dumps(analyze(a.path),indent=2))
