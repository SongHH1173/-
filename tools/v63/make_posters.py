# -*- coding: utf-8 -*-
"""v63 신규 14종 포스터 변환 (800×800 JPEG q88) → ramen-web/images/<id>.jpg
원본은 /workspace/tmpv63/cand/ 에 내려받은 제조사·판매처·보도 실사컷."""
import os
import numpy as np
from PIL import Image, ImageFilter

SRC = "/workspace/tmpv63/cand/"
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
    save(whitecut("kr_shin_yna.jpg", margin=1.03), "nongshim-shin-ramyun-haemul-eomuk")
    save(photo("kr_ghw_9972.jpg", (150, 18, 565, 402), margin=1.04), "gs25-ghwahchun-aju-maeun-jjamppong")
    save(photo("kr_hong.jpg", (400, 95, 800, 515), margin=1.03), "gs25-hong-ramyeon-maeun-cheese-bokkeum")
    save(photo("kr_gop_pk.jpg", (70, 0, 750, 600), margin=1.02), "gs25-ghwahchun-jjajang-gopbaei-cup")

    # 일본 5종
    save(photo("jp_okura.jpg", margin=1.0), "seven-premium-okura-mekabu-katsuokombu-udon")
    save(photo("jp_yos.png", margin=1.04), "lawson-yoshimuraya-tonkotsu-shoyu")
    save(photo("jp_waka.png", margin=1.04), "lawson-wakamusha-tokunou-umakara-tori-taiwan")
    save(photo("jp_ichigen.png", margin=1.04), "lawson-sapporo-ebisoba-ichigen-ebimiso")
    save(photo("jp_niboshi.jpg", (260, 0, 1260, 800), margin=1.02), "famima-niboshimania-kake-niboshi-soba")

    # 해외 5종
    save(whitecut("tw_ttl.jpg", margin=1.03), "tw-ttl-huadiao-chicken-noodle-bowl")
    save(photo("tw_shiaoguang.webp", (95, 200, 520, 630), margin=1.03), "tw-unipresident-shiaoguang-spicy-mushroom-bag")
    save(whitecut("tw_rouzao.jpg", margin=1.02), "tw-unipresident-rouzao-flavor-bag")
    save(whitecut("th_mama.jpg", margin=1.02), "mama-thai-connext-pad-thai-90g")
    save(whitecut("us_nissin.webp", margin=1.05), "nissin-us-cup-noodles-stir-fry-sweet-chili")


if __name__ == "__main__":
    main()
