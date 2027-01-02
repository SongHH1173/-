# -*- coding: utf-8 -*-
"""v64 신규 13종 포스터 변환 (800×800 JPEG q88) → ramen-web/images/<id>.jpg
원본은 /workspace/tmpv64/cand/ 에 내려받은 제조사·판매처·보도 실사컷."""
import os
import numpy as np
from PIL import Image, ImageFilter

SRC = "/workspace/tmpv64/cand/"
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
    print("saved", rid)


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
    save(photo("gs25_ima_og.jpg", (0, 0, 743, 650), margin=1.02), "gs25-imat-iya-ramyeon")
    save(photo("realbeef_leemoonfe.png", margin=1.02), "gs25-real-price-beef-ramyeon")
    save(photo("corncheese.jpg", margin=1.0), "nongshim-corn-cheese-myeon")
    save(whitecut("minicup_1545377667141.jpg", margin=1.03), "nongshim-mini-cup-katsuo-udon")

    # 일본 4종
    save(photo("myojo_tarutaru.jpg", margin=1.02), "myojo-ippeichan-tarutaru-ebifry")
    save(photo("myojo_taiwan.jpg", margin=1.02), "myojo-bekkaku-megami-nagoya-taiwan")
    save(photo("myojo_hanryu.jpg", margin=1.02), "myojo-hanryu-gekikara-carbo")
    save(photo("myojo_kogashi.jpg", margin=1.02), "myojo-ippeichan-kogashi-garlic-tamari")

    # 해외 5종
    save(photo("vedan.png", margin=1.0), "vedan-weiweimian-malatang")
    save(whitecut("weilih.jpg", margin=1.04), "weilih-zhenshuang-garlic-shrimp")
    save(whitecut("mama.jpg", margin=1.03), "mama-oriental-kitchen-chilli-carbonara")
    save(whitecut("nissin_hk.jpg", margin=1.05), "nissin-hk-cup-noodle-tom-yum-goong")
    save(photo("haohao_premium_tcc.png", margin=1.03), "haohao-premium-tom-chua-cay-vn")


if __name__ == "__main__":
    main()
