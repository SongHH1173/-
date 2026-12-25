# -*- coding: utf-8 -*-
"""v49 신규 12종 포스터 변환 + 삼양라면 소컵 단품 컷 교체.

원본은 각 제조사·판매처의 공식 제품컷을 내려받아 /workspace/tmpv49/raw/ 에 둔 것이다.
  - 오뚜기 참깨라면 크리스마스 에디션 용기/컵 : 오뚜기 공식 보도사진(3000×3000)에서 각 제품 크롭
  - 닛신 이세계 합체 2종 : 닛신 공식 제품컷(cdn.nissin.com, 612×720 RGBA)
  - 에이스콕 쥬~っと!×완탕면 마라탕맛 : 에이스콕 공식 제품컷(640×640)
  - 명성 이페이짱 스타미나 키무치 : 명성 공식 제품컷(cdn.nissin.com, 720×410 RGBA)
  - 에이스콕 멘가 우마이 미소 라아멘 : 에이스콕 공식 보도자료 PDF 내장 컷(565×676)
  - 닛신 미국 Bold Tastes of Tokyo 3종 : 닛신 미국 공식 제품컷(PNG, 5입 묶음)
  - 닛신 싱가포르 컵누들 요코하마 돈코츠 : 닛신 싱가포르 공식 제품컷(641×720 RGBA)
  - 닛신 태국 핫 칠리 치킨 카르보나라 : 닛신 태국 공식 제품컷(960×960)
  - 삼양라면 소컵(교체) : Ktown4u 단품 컵 제품컷(600×600 PNG)
"""
import os
import numpy as np
from PIL import Image, ImageFilter

SRC = "/workspace/tmpv49/raw/"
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


def to_square(im, bg=(255, 255, 255)):
    w, h = im.size
    side = max(w, h)
    s2 = int(side * 1.06)
    c = Image.new("RGB", (s2, s2), bg)
    c.paste(im, ((s2 - w) // 2, (s2 - h) // 2))
    up = s2 < 800
    out = c.resize((800, 800), Image.LANCZOS)
    return out.filter(ImageFilter.UnsharpMask(radius=1.1, percent=70 if up else 25, threshold=2))


def crop_square(im, box):
    c = im.crop(box)
    out = c.resize((800, 800), Image.LANCZOS)
    return out.filter(ImageFilter.UnsharpMask(radius=1.0, percent=30, threshold=2))


def main():
    # 오뚜기 참깨라면 크리스마스 에디션 (보도사진에서 용기·컵 각각 크롭)
    im = Image.open(SRC + "ottogi_christmas.jpg").convert("RGB")
    crop_square(im, (390, 1320, 1030, 1960)).save(os.path.join(OUT, "ottogi-sesame-christmas-bowl.jpg"), "JPEG", quality=88, optimize=True)
    crop_square(im, (1050, 1460, 1620, 2030)).save(os.path.join(OUT, "ottogi-sesame-christmas-cup.jpg"), "JPEG", quality=88, optimize=True)

    # 일본 5종
    jobs = {
        "nissin-isekai-seafood-gohandesuyo": "nissin_14004.jpg",
        "nissin-isekai-curry-karamucho": "nissin_14003.jpg",
        "acecook-jut-wonton-malatang": "ace_tzwm.jpg",
        "myojo-ippei-stamina-kimchi": "myojo_14050.jpg",
        "nissin-bold-tokyo-dan-dan-us": "btot_dandan.png",
        "nissin-bold-tokyo-tonkotsu-us": "btot_tonkotsu.png",
        "nissin-bold-tokyo-spicy-miso-us": "btot_miso.png",
        "nissin-sg-yokohama-tonkotsu": "sg_yokohama.png",
        "nissin-th-hot-chili-carbonara": "th_carbonara.png",
    }
    for rid, fn in jobs.items():
        to_square(trim(flatten(Image.open(SRC + fn)))).save(os.path.join(OUT, rid + ".jpg"), "JPEG", quality=88, optimize=True)

    # 에이스콕 멘가 우마이 미소 라아멘 (보도자료 PDF 내장 컷)
    to_square(trim(flatten(Image.open(SRC + "ace_pdf_p0_3.jpeg")))).save(os.path.join(OUT, "acecook-mengaumai-miso-oomori.jpg"), "JPEG", quality=88, optimize=True)

    # 삼양라면 소컵 — 6입 박스 컷 → 단품 컵 컷으로 교체
    to_square(trim(flatten(Image.open(SRC + "samyang_socup_kt.png")))).save(os.path.join(OUT, "samyang-ramyun-small-cup.jpg"), "JPEG", quality=88, optimize=True)

    print("v49 posters written to", OUT)


if __name__ == "__main__":
    main()
