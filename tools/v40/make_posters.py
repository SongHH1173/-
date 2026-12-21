# -*- coding: utf-8 -*-
"""v40 신규 10종 포스터 → ramen-web/images/<id>.jpg (800×800 JPEG q88)."""
from PIL import Image, ImageFilter
import os

SRC = '/workspace/tmpv40/raw/'
OUT = '/workspace/ramen-web/images/'
MAP = [
    ("hanil-pocha-bajirak-kalguksu", "hanil-pocha-bajirak.jpg"),
    ("hanil-mala-flat-noodle-bokki", "hanil-mala-flat-noodle.jpg"),
    ("iga-hankki-nurungji-sujebi", "iga-nurungji-sujebi.jpg"),
    ("gs25-hyeja-jeontong-udon", "gs25-hyeja-udon.jpg"),
    ("gs25-real-deep-kalguksu", "gs25-real-kalguksu-00.jpg"),
    ("seven-jp-chiikawa-haidoku-ramen", "seven-chiikawa-haidoku.png"),
    ("nissin-saikyo-donbei-kamodashi-soba", "nissin-donbei-kamo.jpg"),
    ("nissin-sapporo-ichimaru-ginger-miso", "nissin-ichimaru.jpg"),
    ("nissin-cupnoodle-winter-milk-seafood", "nissin-winter-milk.jpg"),
    ("samyang-buldak-truffle", "samyang-buldak-truffle.png"),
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
    canvas = Image.new('RGB', (side, side), bg)
    canvas.paste(im, ((side - w) // 2, (side - h) // 2))
    up = side < 800
    out = canvas.resize((800, 800), Image.LANCZOS)
    out = out.filter(ImageFilter.UnsharpMask(radius=1.1, percent=70 if up else 25, threshold=2))
    return out


done = 0
for rid, fn in MAP:
    p = SRC + fn
    if not os.path.exists(p):
        raise SystemExit('MISSING ' + p)
    im = flatten(Image.open(p))
    out = to_square(im)
    out.save(OUT + rid + '.jpg', 'JPEG', quality=88, optimize=True)
    done += 1
    print('saved', rid, out.size)
print('saved', done)
