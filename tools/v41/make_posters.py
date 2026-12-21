# -*- coding: utf-8 -*-
"""v41 신규 12종 포스터 → ramen-web/images/<id>.jpg (800×800 JPEG q88)."""
from PIL import Image, ImageFilter
import os

SRC = '/workspace/tmpv41/raw/'
OUT = '/workspace/ramen-web/images/'

# id: (파일명, 크롭(있으면 (l,t,r,b)))
MAP = [
    ("cu-heyroo-cheongyang-jjamppong", "cu-cheongyang-jjamppong-clean.jpg", None),
    ("cu-heyroo-cheongyang-ramen", "cu-heyroo-cheongyang-ramen.jpg", (0, 0, 480, 436)),
    ("maruchan-miso-butter-ramen", "maruchan-miso-butter-ramen.png", None),
    ("myojo-hakata-kazu-barikata-tonkotsu", "myojo-hakata-kazu-barikata-tonkotsu.png", None),
    ("acecook-wakame-bancho-garlic-shoyu", "acecook-wakame-bancho-garlic-shoyu.jpg", None),
    ("maruchan-seimen-cup-moyashi-karamiso", "maruchan-seimen-cup-moyashi-karamiso.png", None),
    ("sanyo-shioramen-donburi-udon", "sanyo-shioramen-donburi-udon.jpg", None),
    ("acecook-daikichi-taidashi-chukasoba", "acecook-daikichi-taidashi-chukasoba.jpg", None),
    ("acecook-soup-taberu-tokuno-toripaitan", "acecook-soup-taberu-tokuno-toripaitan.jpg", None),
    ("sanyo-misomen-tatebig-yasai", "sanyo-misomen-tatebig-yasai.jpg", None),
    ("acecook-daikichi-kanidashi-shio", "acecook-daikichi-kanidashi-shio.jpg", None),
    ("seven-iidashoten-miso-ramen", "seven-iidashoten-miso-ramen.jpg", None),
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
    # 콘텐츠가 작으면 여백을 조금 붙여 상품이 시원해 보이게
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
