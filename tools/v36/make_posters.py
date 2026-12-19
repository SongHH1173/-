# -*- coding: utf-8 -*-
"""v36 신규 50종 포스터 → images/<id>.jpg (800×800 JPEG)."""
from PIL import Image, ImageFilter
import os, sys
SRC='/workspace/tmpv36/raw/'
OUT='/workspace/ramen-web/images/'
sys.path.insert(0,'/workspace/ramen-web/tools/v36')
import items_v36 as M

def to_square(im, bg=(255,255,255), sharpen=True):
    if im.mode in ('RGBA','LA','P'):
        im=im.convert('RGBA'); base=Image.new('RGB',im.size,bg); base.paste(im,mask=im.split()[3]); im=base
    else:
        im=im.convert('RGB')
    w,h=im.size; side=max(w,h)
    canvas=Image.new('RGB',(side,side),bg)
    canvas.paste(im,((side-w)//2,(side-h)//2))
    up=side<800
    out=canvas.resize((800,800), Image.LANCZOS)
    if up or sharpen: out=out.filter(ImageFilter.UnsharpMask(radius=1.1, percent=60 if up else 30, threshold=2))
    return out

done=0
for it in M.ITEMS:
    rid=it['id']; src=SRC+rid+'.jpg'
    if not os.path.exists(src): print('MISSING',rid); continue
    im=Image.open(src); out=to_square(im)
    p=OUT+rid+'.jpg'; out.save(p,'JPEG',quality=88,optimize=True); done+=1
print('saved',done)
