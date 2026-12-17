#!/usr/bin/env python3
"""把頂面「後窄前寬」的透視拉直：指定列範圍內，每列左右邊緣（外框＋邊條 e 像素）推到該範圍最外側，中間用邊條內側那一格的顏色補滿；桌上物件不動。
  unpersp.py <png> <y0> <y1> [--e 3] [--stretch] [--amount 0.5]   --stretch：整列等比拉滿（地毯這類上面沒東西的）
直接覆蓋 png，並重做同名 _4x.png。"""
import sys,argparse;sys.dont_write_bytecode=True
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'grandpa-art/scripts'));import asset as A
a=argparse.ArgumentParser();a.add_argument('png');a.add_argument('y0',type=int);a.add_argument('y1',type=int);a.add_argument('--e',type=int,default=3);a.add_argument('--stretch',action='store_true');a.add_argument('--amount',type=float,default=1.0,help='拉直的比例：1＝完全垂直，0.5＝收窄量減半（保留一點點往內收）');a=a.parse_args()
im=A.load(a.png);W=len(im[0])
op=lambda p:len(p)==3 or p[3]>200
span=lambda r:(lambda xs:(xs[0],xs[-1]) if xs else None)([x for x in range(W) if op(r[x])])
S={y:span(im[y]) for y in range(a.y0,a.y1+1) if span(im[y])}
LT=min(s[0] for s in S.values());RT=max(s[1] for s in S.values())
for y,(L,R) in S.items():
  r=im[y];n=list(r)
  if a.stretch:
    for x in range(LT,RT+1): n[x]=r[L+round((x-LT)*(R-L)/max(1,RT-LT))]
  else:
    e=a.e;lt=round(L+a.amount*(LT-L));rt=round(R+a.amount*(RT-R))
    for i in range(e): n[lt+i]=r[L+i]; n[rt-i]=r[R-i]
    for x in range(lt+e,L+e): n[x]=r[L+e]
    for x in range(R-e+1,rt-e+1): n[x]=r[R-e]
  im[y]=n
A.save(a.png,im,1);A.save(a.png.replace('.png','_4x.png'),im,4)
print('OK',a.png,'列',a.y0,'-',a.y1,'→ 左右',LT,RT)
