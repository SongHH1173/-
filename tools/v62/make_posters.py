# -*- coding: utf-8 -*-
"""v62 신규 14종 포스터 변환 (800×800 JPEG q88) → ramen-web/images/<id>.jpg
원본은 /workspace/tmpv62/cand/ 에 내려받은 제조사·판매처·보도 실사컷.
"""
import os
import numpy as np
from PIL import Image, ImageFilter

SRC = "/workspace/tmpv62/cand/"
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "images")


def flatten(im, bg=(255, 255, 255)):
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        base = Image.new("RGB", im.size, bg)
        base.paste(im, mask=im.split()[3])
        return base
    return im.convert("RGB")


def trim(im, pad=0.04, thr=735):
    a = np.asarray(im).astype(int)
    mask = (a.sum(axis=2) < thr)
    ys, xs = np.where(mask)
    if len(xs) == 0:
        return im
    l, r, t, b = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    w, h = r - l, b - t
    l = max(0, int(l - w * pad)); r = min(im.size[0], int(r + w * pad))
    t = max(0, int(t - h * pad)); b = min(im.size[1], int(b + h * pad))
    return im.crop((l, t, r, b))


def to_square(im, bg=(255, 255, 255), margin=1.04):
    w, h = im.size
    side = max(w, h)
    s2 = int(side * margin)
    c = Image.new("RGB", (s2, s2), bg)
    c.paste(im, ((s2 - w) // 2, (s2 - h) // 2))
    up = s2 < 800
    out = c.resize((800, 800), Image.LANCZOS)
    return out.filter(ImageFilter.UnsharpMask(radius=1.1, percent=75 if up else 25, threshold=2))


def save(im, rid):
    im.save(os.path.join(OUT, rid + ".jpg"), "JPEG", quality=88, optimize=True)


def whitecut(name, box=None, margin=1.03):
    im = flatten(Image.open(SRC + name))
    if box:
        im = im.crop(box)
    return to_square(trim(im), margin=margin)


def photo(name, box=None, margin=1.02):
    im = flatten(Image.open(SRC + name))
    if box:
        im = im.crop(box)
    return to_square(im, margin=margin)


def main():
    # 국내 4종
    save(whitecut("kr_chunsam.jpg", margin=1.02), "homeplus-chunsam-jjajang-nonfried")
    save(whitecut("kr_leebong.jpg", margin=1.02), "homeplus-leebong-jjamppong-nonfried")
    save(whitecut("kr_nobrand.jpg", margin=1.02), "nobrand-ramyeon-han-geureut")
    save(whitecut("cand2_cu_a.jpg", margin=1.03), "cu-ganjjamppong-bokkeum-noodle")

    # 일본 5종
    save(whitecut("jp_swicy.png"), "samyang-swicy-buldak-big-cup-jp")
    save(photo("cand2_seico_a.jpg", (600, 0, 1360, 1440), margin=1.02), "seicomart-toridashi-shio-soba")
    save(whitecut("cand2_kuromayu_coco.webp"), "seven-premium-kuro-mayu-tonkotsu")
    save(whitecut("jp_tomita.jpg"), "seven-premium-gold-tomita-tonkotsu-gyokai")
    save(whitecut("jp_wakame.jpg"), "seven-premium-wakame-asari-shio")

    # 해외 5종
    save(photo("us_nomi_beef.jpg", margin=1.0), "nomi-umami-beef-us")
    save(photo("us_nomi_chicken.jpg", margin=1.0), "nomi-golden-chicken-us")
    save(photo("us_nomi_curry.jpg", margin=1.0), "nomi-tokyo-curry-us")
    save(photo("us_nomi_garlic.jpg", margin=1.0), "nomi-black-garlic-us")
    save(photo("th_nissin_cup.png", margin=1.0), "nissin-th-korean-hot-chili-carbonara-cup")


if __name__ == "__main__":
    main()
