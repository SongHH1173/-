# -*- coding: utf-8 -*-
"""v43 신규 14종 포스터 → ramen-web/images/<id>.jpg (800×800 JPEG q88)."""
from PIL import Image, ImageFilter
import os

SRC = '/workspace/tmpv43/raw/'
OUT = '/workspace/ramen-web/images/'

# id: (파일명, 크롭(있으면 (l,t,r,b)))
MAP = [
    ("baekje-myeolchi-rice-noodle", "baekje_myeolchi.jpg", None),
    ("baekje-pagomtang-rice-noodle", "baekje_pagomtang.jpg", None),
    ("samyang-buldak-bokkeumtang-bigcup", "samyang_bdt_big.jpg", None),
    ("nongshim-shin-black-bigbowl", "nongshim_black_big.jpg", None),
    ("samyang-ramyun-small-cup", "gm_sy_1000.jpg", None),
    ("ottogi-yeol-bigcup", "yeol_a.jpg", None),
    ("sanyo-kuzefuku-wafu-curry-udon", "sanyo_kare.jpg", None),
    ("acecook-fm-peperon-tamago-mazesoba", "fm_peperon.jpg", None),
    ("acecook-fm-tantan-mazesoba", "fm_tantan.jpg", None),
    ("seven-onion-gratin-noodle", "seven_onion.jpg", None),
    ("myojo-shinasobaya-kake-shoyu-ramen", "fm_shinasobaya.jpg", None),
    ("myojo-charumera-shoten-taidashi-shoyu", "myojo_shoten.jpg", None),
]


def flatten(im, bg=(255, 255, 255)):
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA')
        base = Image.new('RGB', im.size, bg)
        base.paste(im, mask=im.split()[3])
        return base
    return im.convert('RGB')


def to_square(im, bg=(255, 255, 255)):
    w, h = im.size
    side = max(w, h)
    side2 = int(side * 1.06)
    canvas = Image.new('RGB', (side2, side2), bg)
    canvas.paste(im, ((side2 - w) // 2, (side2 - h) // 2))
    up = side2 < 800
    out = canvas.resize((800, 800), Image.LANCZOS)
    out = out.filter(ImageFilter.UnsharpMask(radius=1.1, percent=70 if up else 25, threshold=2))
    return out


done = 0
for rid, fn, crop in MAP:
    p = SRC + fn
    if not os.path.exists(p):
        raise SystemExit('MISSING ' + p)
    im = flatten(Image.open(p))
    if crop:
        im = im.crop(crop)
    out = to_square(im)
    out.save(OUT + rid + '.jpg', 'JPEG', quality=88, optimize=True)
    done += 1
    print('saved', rid, out.size)
print('saved', done)
