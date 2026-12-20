# -*- coding: utf-8 -*-
"""v39 신규 16종 포스터 → ramen-web/images/<id>.jpg (800×800 JPEG q88)."""
from PIL import Image, ImageChops, ImageFilter
import os

SRC = '/workspace/tmpv39/raw/'
OUT = '/workspace/ramen-web/images/'
MAP = [
    ("paldofood-ari-truffle-cup", "paldo-truffle.png", "trim"),
    ("paldofood-ari-gochujang-butter-cup", "paldo-gochujang.png", "trim"),
    ("paldofood-ari-huchu-rabokki-cup", "paldo-huchu.png", "trim"),
    ("cu-deulkkae-nurungji-sujebi", "cu-deulkkae.png", "plain"),
    ("cu-fried-kimchi-nabe-udon", "cu-nabe.jpg", "plain"),
    ("shin-heritage", "shin-heritage-ns.jpg", "trim"),
    ("nissin-cupnoodle-domino-chili-tomato", "nissin-domino.jpg", "plain"),
    ("nissin-cupnoodle-gindaco", "nissin-gindaco.jpg", "plain"),
    ("nissin-cupnoodle-karamucho", "nissin-karamucho.jpg", "plain"),
    ("nissin-cupnoodle-gohandesuyo", "nissin-gohandesuyo.jpg", "plain"),
    ("nissin-cupnoodle-black-pepper-crab", "nissin-blackpepper.jpg", "plain"),
    ("nissin-cupnoodle-mentaiko-creamy-seafood-big", "nissin-mentaiko.jpg", "plain"),
    ("samyang-buldak-swicy", "samyang-swicy.png", "plain"),
    ("indomie-korean-k-rose", "indomie-krose.webp", "plain"),
    ("indomie-korean-spicy-ramyeon", "indomie-spicy.webp", "plain"),
    ("indomie-korean-fiery-chikin", "indomie-fiery.webp", "plain"),
]


def flatten(im, bg=(255, 255, 255)):
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA')
        base = Image.new('RGB', im.size, bg)
        base.paste(im, mask=im.split()[3])
        return base
    return im.convert('RGB')


def trim_white(im, thresh=16, pad=18):
    bg = Image.new('RGB', im.size, (255, 255, 255))
    diff = ImageChops.difference(im, bg).convert('L')
    mask = diff.point(lambda v: 255 if v > thresh else 0)
    bbox = mask.getbbox()
    if not bbox:
        return im
    x0, y0, x1, y1 = bbox
    x0 = max(0, x0 - pad); y0 = max(0, y0 - pad)
    x1 = min(im.width, x1 + pad); y1 = min(im.height, y1 + pad)
    return im.crop((x0, y0, x1, y1))


def to_square(im, bg=(255, 255, 255)):
    w, h = im.size
    side = max(w, h)
    canvas = Image.new('RGB', (side, side), bg)
    canvas.paste(im, ((side - w) // 2, (side - h) // 2))
    up = side < 800
    out = canvas.resize((800, 800), Image.LANCZOS)
    out = out.filter(ImageFilter.UnsharpMask(radius=1.1, percent=70 if up else 25, threshold=2))
    return out


done = 0
for rid, fn, mode in MAP:
    p = SRC + fn
    if not os.path.exists(p):
        print('MISSING', rid, p); continue
    im = flatten(Image.open(p))
    if mode == "trim":
        im = trim_white(im)
    out = to_square(im)
    out.save(OUT + rid + '.jpg', 'JPEG', quality=88, optimize=True)
    done += 1
    print('saved', rid, out.size)
print('saved', done)
