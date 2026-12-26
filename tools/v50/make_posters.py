# -*- coding: utf-8 -*-
"""v50 신규 12종 포스터 변환 (800×800 JPEG q88) → ramen-web/images/<id>.jpg

원본은 각 제조사·판매처·보도사진에서 내려받아 /workspace/tmpv50/cand/ 에 둔 것.
  - 오뚜기 컵누들 똠얌꿍 쌀국수 : 메가마트몰 제품컷(960×960)
  - CU 헤이루 라면득템 : 파이낸셜뉴스 제품컷(555×608)
  - 닛신 야키소바 U.F.O. 대형 붓코이 : 닛신 공식 제품컷(cdn 14061, 720×567)
  - 명성 와카샤치야 카레우동 : 닛신(명성) 공식 제품컷(cdn 14011, 720×636)
  - 에이스콕 곤신노잇핀 완탕 미소 대형 : 에이스콕 공식 제품컷(640×640)
  - 마루짱 QTTA 한국풍 로제 크림 : 동양수산 공식 제품컷(306×382)
  - 마루짱 신슌야 본점 황금빛 닭 중화소바 : 동양수산 보도자료 PDF 제품컷(935×935)
  - 농심 KPDH 신라면 조이 (US) : 인스타카트 제품컷(600×600)
  - 농심 KPDH 조이 버거 히어로 (US) : 월드마켓 제품컷(3000×3000)
  - CJ 오야! 미고랭 크리미 뻐다스 : ASTRO 제품컷(900×900)
  - CJ 오야! 칼두 툴랑 사피 뻐다스 : ASTRO 제품컷(900×900)
  - 대만주×구아이 5향 철판풍 건면 : ETtoday 보도사진(4800×3429)에서 컵면 크롭
"""
import os
import numpy as np
from PIL import Image, ImageFilter

SRC = "/workspace/tmpv50/cand/"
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


def save(im, rid):
    im.save(os.path.join(OUT, rid + ".jpg"), "JPEG", quality=88, optimize=True)


def main():
    # 국내 2종
    save(to_square(trim(flatten(Image.open(SRC + "k1_cupnoodle_tomyum.jpg")))), "ottogi-cupnoodle-tomyum-rice-noodle")
    save(to_square(trim(flatten(Image.open(SRC + "k2c_fn_deuktem.jpg")))), "cu-heyroo-ramyeon-deuktem")
    # 일본 5종 (2027-01 신제품)
    save(to_square(trim(flatten(Image.open(SRC + "jp_ufo.jpg")))), "nissin-ufo-oomori-bukkkoi-buta-ninniku-shoyu")
    save(to_square(trim(flatten(Image.open(SRC + "jp_waka.jpg")))), "myojo-wakashachiya-koku-uma-curry-udon")
    save(to_square(trim(flatten(Image.open(SRC + "jp_konshin.jpg")))), "acecook-konshin-ippin-tokusei-wantan-miso-oomori")
    save(to_square(trim(flatten(Image.open(SRC + "jp_qtta.jpg")))), "maruchan-qtta-kankoku-rose-cream")
    save(to_square(trim(flatten(Image.open(SRC + "pdf_shinjun_39.jpeg")))), "maruchan-shinjun-ya-honjo-kinjiki-tori-chuka")
    # 해외 5종
    save(to_square(trim(flatten(Image.open(SRC + "u1_zoey.jpeg")))), "nongshim-kpdh-shin-ramyun-zoey-us")
    save(to_square(trim(flatten(Image.open(SRC + "u2c_wm_burger.jpg")))), "nongshim-kpdh-zoey-burger-hero-us")
    save(to_square(trim(flatten(Image.open(SRC + "id_083339490_creamy.png")))), "cj-ohya-mi-goreng-creamy-pedas-id")
    save(to_square(trim(flatten(Image.open(SRC + "id_083424879.png")))), "cj-ohya-mi-kuah-kaldu-tulang-sapi-pedas-id")
    # 대만 — 보도사진에서 5향 철판풍 건면 컵면만 크롭
    im = Image.open(SRC + "t_9041644.jpg").convert("RGB")
    save(crop_square(im, (1580, 40, 2900, 1360)), "taiwan-ttl-guai-five-spice-teppan-dry-noodle")
    print("v50 posters written to", OUT)


if __name__ == "__main__":
    main()
