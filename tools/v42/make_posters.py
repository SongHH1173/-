# -*- coding: utf-8 -*-
"""v42 신규 12종 포스터 → ramen-web/images/<id>.jpg (800×800 JPEG q88)."""
from PIL import Image, ImageFilter
import os

SRC = '/workspace/tmpv42/raw/'
OUT = '/workspace/ramen-web/images/'

# id: (파일명, 크롭(있으면 (l,t,r,b)))
MAP = [
    ("samlip-haimyeon-jang-kalguksu", "samlip-haimyeon-jang-kalguksu.jpg", None),
    ("samlip-haimyeon-gwangcheon-kim-udon", "samlip-haimyeon-gwangcheon-kim-udon.jpg", None),
    ("hanil-bon-gojang-katsuo-udon", "hanil-bon-gojang-katsuo-udon.jpg", None),
    ("hanil-bon-gojang-eolkeun-yubu-udon", "hanil-bon-gojang-eolkeun-yubu-udon.jpg", None),
    ("hanil-jeongtong-twigim-udon", "hanil-jeongtong-twigim-udon.jpg", None),
    ("ottogi-jeju-ttot-cup", "ottogi-jeju-ttot-cup.jpg", None),
    ("ottogi-mensarang-yubu-udon-2p", "ottogi-mensarang-etc.jpg", None),
    ("nissin-cupnoodle-miso", "nissin-cupnoodle-miso.jpg", None),
    ("nissin-cupnoodle-karamiso", "karamiso_65742.png", (0, 0, 452, 505)),
    ("maruchan-akai-kitsune-udon-higashi", "maruchan-akai-kitsune-udon-higashi.png", None),
    ("maruchan-midori-no-tanuki-soba-higashi", "maruchan-midori-no-tanuki-soba-higashi.png", None),
    ("sanyo-cupstar-shoyu", "sanyo-cupstar-shoyu.jpg", None),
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
