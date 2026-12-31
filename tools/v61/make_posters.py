# -*- coding: utf-8 -*-
"""v61 신규 13종 포스터 변환 (800×800 JPEG q88) → ramen-web/images/<id>.jpg
원본은 /workspace/tmpv61/cand/ 에 내려받은 제조사·판매처·보도 실사컷.
"""
import os
import numpy as np
from PIL import Image, ImageFilter

SRC = "/workspace/tmpv61/cand/"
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
    save(photo("kr_shin_newyear.jpg", (0, 360, 800, 740), margin=1.02), "nongshim-shin-cup-newyear-2027")
    save(photo("kr_gs25_buldak_udon_nov.jpg", (140, 70, 610, 560), margin=1.0), "gs25-bonjang-buldak-udon")
    save(whitecut("kr_samyang_basil.jpg"), "samyang-basil-cream-buldak-udon")
    save(whitecut("kr_gs25_spicy_udon.jpg", margin=1.02), "gs25-bonjang-instant-spicy-udon")

    # 일본 4종
    save(whitecut("jp_omotenashi_chuka.jpg"), "acecook-omotenashi-kuroshichimi-chukasoba")
    save(whitecut("jp_omotenashi_udon.jpg"), "acecook-omotenashi-kuroshichimi-udon")
    save(whitecut("jp_sanyo_onomichi_alt.jpg"), "sanyo-cupstar-karaguchi-onomichi-chukasoba")
    save(whitecut("jp_sanyo_misotan_qoo.jpg"), "sanyo-newtantan-misotan-tatebig")

    # 해외 5종
    save(whitecut("th_waiwai_cumin.jpg"), "waiwai-wow-moopad-cumin-th")
    save(whitecut("th_waiwai_porkribs.jpg"), "waiwai-wow-pork-ribs-black-pepper-th")
    save(whitecut("th_waiwai_chicken.jpg"), "waiwai-wow-spicy-crispy-chicken-th")
    save(whitecut("vn_haohao_tomxao.jpg", (190, 80, 430, 300)), "haohao-mixao-tom-xao-chua-ngot-vn")
    save(whitecut("tw_yiduzan_cilantro.jpg"), "weilih-yiduzan-cilantro-beef-noodle-tw")


if __name__ == "__main__":
    main()
