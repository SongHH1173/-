# -*- coding: utf-8 -*-
"""v44 신규 12종 포스터 → ramen-web/images/<id>.jpg (800×800 JPEG q88).

원본: /workspace/tmpv44/raw/ 에 내려받은 제조사·판매처 제품컷.
흰 배경 여백을 잘라(trim) 정사각형 800×800으로 저장한다.
"""
from PIL import Image, ImageFilter
import numpy as np
import os

SRC = '/workspace/tmpv44/raw/'
OUT = '/workspace/ramen-web/images/'

MAP = [
    ("pulmuone-seoul-kalguksu", "seoul_kalguksu.jpg", None),
    ("acecook-corn-shio-butter", "ace_corn.jpg", None),
    ("acecook-asari-shoyu-butter", "ace_asari.jpg", None),
    ("seven-premium-sendai-karamiso", "seven_sendai.jpg", (2, 25, 276, 324)),
    ("myojo-ippei-chan-yakisoba", "myojo_ippei.jpg", None),
    ("acecook-supercup-tonkotsu", "ace_supercup.jpg", None),
    ("unipresident-manhan-tsaoshao-beef", "tw_manhan.jpg", None),
    ("unipresident-laotan-suancai-beef", "cn_laotan_orig.jpg", None),
    ("luckyme-pancit-canton-chilimansi", "ph_chilimansi.webp", None),
    ("popmie-ayam-bawang", "id_popmie.jpg", None),
    ("waiwai-tom-yum-shrimp", "th_waiwai.jpg", None),
    ("maggi-kari", "my_maggi_1.jpg", None),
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


for rid, fn, crop in MAP:
    im = flatten(Image.open(SRC + fn))
    if crop:
        im = im.crop(crop)
    # Sendai 는 crop 하면 이미 흰 여백이 포함되므로 trim 생략
    if rid != "seven-premium-sendai-karamiso":
        im = trim(im)
    to_square(im).save(OUT + rid + '.jpg', 'JPEG', quality=88, optimize=True)
    print('saved', rid)
