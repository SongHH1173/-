# -*- coding: utf-8 -*-
"""v37 신규 13종 포스터 → ramen-web/images/<id>.jpg (800×800 JPEG q88)."""
from PIL import Image, ImageFilter
import os

SRC = '/workspace/tmpv37/raw/'
OUT = '/workspace/ramen-web/images/'
MAP = [
    ("chilgab-buldak-jjolmyeon-cup", "chilgab-buldak-jjolmyeon-cup.jpg"),
    ("hanil-katsu-cold-soba-cup", "hanil-katsu-cold-soba-cup.jpg"),
    ("hanil-kimchi-bokkeum-udon-cup", "hanil-kimchi-bokkeum-udon-cup.jpg"),
    ("yeokjeon-kimchi-udon-cup", "yeokjeon-kimchi-udon-cup.jpg"),
    ("emart24-golbaengi-bibimyeon", "emart-golbaengi-bibim.jpg"),
    ("emart24-gochujang-jeyuk-bokkeum-myeon", "emart-gochujang-jeyuk.jpg"),
    ("nissin-raoh-shoyu", "nissin-raoh-shoyu.jpg"),
    ("sapporo-ichiban-shio", "sapporo-ichiban-shio.jpg"),
    ("nissin-cupnoodle-curry", "nissin-cupnoodle-curry.jpg"),
    ("peyoung-sauce-yakisoba", "gb0.jpg"),
    ("masterkong-laotan-beef", "masterkong-laotan-beef.jpg"),
    ("unipresident-rouzao-bowl", "unipres6.img"),
    ("luckyme-pancit-canton", "luckyme4.img"),
]

def to_square(im, bg=(255, 255, 255)):
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA')
        base = Image.new('RGB', im.size, bg)
        base.paste(im, mask=im.split()[3])
        im = base
    else:
        im = im.convert('RGB')
    w, h = im.size
    side = max(w, h)
    canvas = Image.new('RGB', (side, side), bg)
    canvas.paste(im, ((side - w) // 2, (side - h) // 2))
    up = side < 800
    out = canvas.resize((800, 800), Image.LANCZOS)
    out = out.filter(ImageFilter.UnsharpMask(radius=1.1, percent=60 if up else 25, threshold=2))
    return out

done = 0
for rid, fn in MAP:
    p = SRC + fn
    if not os.path.exists(p):
        print('MISSING', rid, p); continue
    out = to_square(Image.open(p))
    out.save(OUT + rid + '.jpg', 'JPEG', quality=88, optimize=True)
    done += 1
print('saved', done)
