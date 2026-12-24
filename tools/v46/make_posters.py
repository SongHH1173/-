# -*- coding: utf-8 -*-
"""v46 신규 12종 포스터 → ramen-web/images/<id>.jpg (800×800 JPEG q88).

원본: /workspace/tmpv46/raw/ 에 내려받은 제조사·판매처 제품컷.
흰 배경 여백을 잘라(trim) 정사각형 800×800으로 저장한다.
세븐일레븐 모츠나베는 제품컷(컵+그릇+소스)에서 왼쪽 컵만 잘라 쓴다.
"""
from PIL import Image, ImageFilter
import numpy as np
import os

SRC = '/workspace/tmpv46/raw/'
OUT = '/workspace/ramen-web/images/'

MAP = [
    ("cu-miseong-haejang-pollock", "cu-miseong-haejang-pollock.jpg", None),
    ("cu-miseong-haejang-eomuk", "cu-miseong-haejang-eomuk.jpg", None),
    ("seven-premium-hakata-motsunabe-ramen", "seven-hakata-motsunabe-ramen.jpg", (16, 0, 320, 470)),
    ("nissin-mao-daimaou-miso", "nissin-mao-daimaou-miso.jpg", None),
    ("myojo-megami-sapporo-black-shoyu", "myojo-megami-sapporo-black-shoyu.jpg", None),
    ("sanyo-goma-mania-tantanmen", "sanyo-goma-mania-tantanmen.jpg", None),
    ("nissin-cupnoodles-spicy-birria-beef-us", "nissin-cupnoodles-spicy-birria-beef-us.png", None),
    ("nissin-cupnoodles-spicy-jalapeno-chicken-us", "nissin-cupnoodles-spicy-jalapeno-chicken-us.png", None),
    ("nissin-geki-kimcheese-in", "nissin-geki-kimcheese-in.jpg", None),
    ("nissin-geki-truffcarbo-in", "nissin-geki-truffcarbo-in.jpg", None),
    ("luckyme-pancit-canton-original-barbecue", "luckyme-pancit-canton-original-bbq.jpg", None),
    ("luckyme-pancit-canton-extra-hot-chili-cheese", "luckyme-pancit-canton-hot-chili-cheese.jpg", None),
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
        # 크롭 뒤 흰 여백만 남는 부분을 다시 잘라낸다
        im = trim(im)
    else:
        im = trim(im)
    to_square(im).save(OUT + rid + '.jpg', 'JPEG', quality=88, optimize=True)
    print('saved', rid, os.path.getsize(OUT + rid + '.jpg'))
