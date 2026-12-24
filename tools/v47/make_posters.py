# -*- coding: utf-8 -*-
"""v47 신규 12종 포스터 → ramen-web/images/<id>.jpg (800×800 JPEG q88).

원본: /workspace/tmpv47/raw/ 에 내려받은 제조사·판매처 제품컷.
흰 배경 여백을 잘라(trim) 정사각형 800×800으로 저장한다.
"""
from PIL import Image, ImageFilter
import numpy as np
import os

SRC = '/workspace/tmpv47/raw/'
OUT = '/workspace/ramen-web/images/'

MAP = [
    ("nongshim-kaguri-bag", "kaguri-danuri.jpg"),
    ("ottogi-snackmyeon-bigcup", "snackmyeon-bigcup-detail.jpg"),
    ("acecook-wakame-ramen-goma-shoyu", "acecook-wakame.jpg"),
    ("sanyo-cupstar-miso", "cupstar-miso.jpg"),
    ("nissin-donbei-tempura-soba-east", "donbei-shopify.png"),
    ("sanyo-cupstar-curry-udon", "cupstar-curry.jpg"),
    ("nissin-cupnoodles-protein-hot-spicy-chicken-us", "nissin-protein-hotspicy.jpg"),
    ("nissin-cupnoodles-vampire-noodles-us", "nissin-vampire-wm.jpg"),
    ("indomie-goreng-cabe-ijo", "indomie-cabe-ijo3.jpg"),
    ("maggi-korean-bbq-chicken-in", "maggi-kbbq.webp"),
    ("mama-cup-creamy-tom-yum-kung", "mama-creamy-tomyum.jpg"),
    ("unipresident-laiyike-shrimp-fishcake", "laiyike-shrimp.jpg"),
]


def flatten(im, bg=(255, 255, 255)):
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA')
        base = Image.new('RGB', im.size, bg)
        base.paste(im, mask=im.split()[3])
        return base
    return im.convert('RGB')


def trim(im, pad=0.04):
    a = np.asarray(im).astype(int)
    mask = (a.sum(axis=2) < 735)
    ys, xs = np.where(mask)
    if len(xs) == 0:
        return im
    l, r, t, b = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    w, h = r - l, b - t
    l = max(0, int(l - w * pad)); r = min(im.size[0], int(r + w * pad))
    t = max(0, int(t - h * pad)); b = min(im.size[1], int(b + h * pad))
    return im.crop((l, t, r, b))


def to_square(im, bg=(255, 255, 255)):
    w, h = im.size
    side = max(w, h)
    side2 = int(side * 1.06)
    canvas = Image.new('RGB', (side2, side2), bg)
    canvas.paste(im, ((side2 - w) // 2, (side2 - h) // 2))
    up = side2 < 800
    out = canvas.resize((800, 800), Image.LANCZOS)
    return out.filter(ImageFilter.UnsharpMask(radius=1.1, percent=70 if up else 25, threshold=2))


for rid, fn in MAP:
    im = flatten(Image.open(SRC + fn))
    im = trim(im)
    to_square(im).save(OUT + rid + '.jpg', 'JPEG', quality=88, optimize=True)
    print('saved', rid, os.path.getsize(OUT + rid + '.jpg'))
