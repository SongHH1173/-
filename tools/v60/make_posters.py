# -*- coding: utf-8 -*-
"""v60 신규 12종 포스터 변환 (800×800 JPEG q88) → ramen-web/images/<id>.jpg
원본은 /workspace/tmpv60/cand/ 에 내려받은 제조사·판매처·보도 실사컷.
"""
import os
import numpy as np
from PIL import Image, ImageFilter

SRC = "/workspace/tmpv60/cand/"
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


def center_square(im, box=None):
    if box:
        return im.crop(box)
    w, h = im.size
    s = min(w, h)
    return im.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s))


def save(im, rid):
    im.save(os.path.join(OUT, rid + ".jpg"), "JPEG", quality=88, optimize=True)


def main():
    # 국내 4종
    save(to_square(center_square(Image.open(SRC + "gh_4.png").convert("RGB"), (0, 0, 672, 636)), margin=1.02), "gs25-ghwahchun-bul-jjajang")
    save(to_square(center_square(Image.open(SRC + "kr_yuk_small.jpg").convert("RGB"), (0,0,712,708)), margin=1.01), "ottogi-yukgaejang-smallcup")
    save(to_square(Image.open(SRC + "kr_kong_plus.jpg").convert("RGB"), margin=1.01), "chungjungone-kongdambaek-plus")
    save(to_square(Image.open(SRC + "kr_kong_gold.jpg").convert("RGB"), margin=1.01), "chungjungone-kongdambaek-gold")

    # 일본 4종
    save(to_square(center_square(Image.open(SRC + "jp_edamame.jpg").convert("RGB"), (190, 0, 610, 420)), margin=1.02), "seven-premium-edamame-salmon-cream-udon")
    save(to_square(Image.open(SRC + "jp_bisque.jpg").convert("RGB"), margin=1.0), "seven-premium-ebi-bisque-noodle")
    save(to_square(center_square(Image.open(SRC + "jp_chanpon.jpg").convert("RGB"), (95, 0, 605, 475)), margin=1.02), "maruchan-seimen-cup-korean-seafood-chanpon")
    save(to_square(center_square(Image.open(SRC + "jp_tororo.jpg").convert("RGB"), (95, 0, 605, 475)), margin=1.02), "seven-premium-tororo-konbu-ume-udon")

    # 해외 4종
    im = Image.open(SRC + "ov_protein_beef.png").convert("RGBA")
    bg = Image.new("RGBA", im.size, (255,255,255,255)); bg.alpha_composite(im)
    save(to_square(bg.convert("RGB"), margin=1.01), "nissin-cup-noodles-protein-rich-savory-beef-us")
    save(to_square(Image.open(SRC + "ov_protein_chicken.jpg").convert("RGB"), margin=1.01), "nissin-cup-noodles-protein-rich-savory-chicken-us")
    save(to_square(center_square(Image.open(SRC + "ov_haohao.webp").convert("RGB"), (200,0,900,700)), margin=1.02), "haohao-sa-te-hanh-tim-vn")
    save(to_square(center_square(Image.open(SRC + "tw_shuai_1.jpg").convert("RGB"), (1000,0,3450,2450)), margin=1.02), "shuishui-zaoka-numbing-milky-beef-noodle-tw")


if __name__ == "__main__":
    main()
