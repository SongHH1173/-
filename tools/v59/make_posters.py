# -*- coding: utf-8 -*-
"""v59 신규 12종 포스터 변환 (800×800 JPEG q88) → ramen-web/images/<id>.jpg

원본은 각 제조사·판매처·보도자료·제품 실사에서 내려받아 /workspace/tmpv59/cand/ 에 둔 것.
  - 농심 떡국면 : 농심 브랜드 페이지 제품컷(1920×504)에서 봉지 부분 크롭
  - 팔도 한돈라면 : 팔도 공식 제품컷(585×466)
  - CU 한일 카키아게 튀김우동 : CU 판매 상품컷(370×370)
  - 오뚜기 면사랑 열김치우동 : 롯데마트 제타 상품컷(300×300)
  - 일본 4종 : 야마다이·산요식품·에이스콕·세븐일레븐 공식 제품컷
  - 윰윰 2종 : 니코니코타이마켓 판매 상품 실사(669×498, 555×555)
  - 팝미 포켓몬 2종 : angsub 판매 상품컷(1080×1080)에서 위쪽 컵 부분 크롭
"""
import os
import numpy as np
from PIL import Image, ImageFilter

SRC = "/workspace/tmpv59/cand/"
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


def main():
    # 국내 4종
    tk = Image.open(SRC + "kr_tteokguk_619.jpg").convert("RGB").crop((735, 30, 1150, 490))
    save(to_square(trim(tk, pad=0.02), margin=1.03), "nongshim-tteokgukmyeon")
    save(to_square(trim(flatten(Image.open(SRC + "kr_handon_p.png")), pad=0.02), margin=1.03), "paldo-handon-ramen")
    save(to_square(trim(flatten(Image.open(SRC + "kr_kakiage.png")), pad=0.02), margin=1.03), "cu-hanil-kakiage-tempura-udon")
    save(to_square(Image.open(SRC + "kr_kimchi_300.jpg").convert("RGB"), margin=1.0), "ottogi-myeonsarang-yeol-kimchi-udon")

    # 일본 4종
    save(to_square(trim(Image.open(SRC + "jp_negimiso1.jpg").convert("RGB"), pad=0.02), margin=1.03), "yamadai-sugomen-negimiso-udon-hen")
    save(to_square(trim(Image.open(SRC + "jp_tenkai.jpg").convert("RGB"), pad=0.02), margin=1.02), "sanyo-tenkaippin-kyoto-toripaitan-tatebig")
    save(to_square(trim(Image.open(SRC + "jp_wasabi.jpg").convert("RGB"), pad=0.02), margin=1.02), "acecook-jut-wonton-wasabi-shio")
    ak = Image.open(SRC + "jp_akatanuki.jpg").convert("RGB").crop((10, 10, 340, 480))
    save(to_square(trim(ak, pad=0.02), margin=1.03), "maruchan-aka-tanuki-ten-udon")

    # 해외 4종
    save(to_square(trim(Image.open(SRC + "th_jumbo_niko.jpg").convert("RGB"), pad=0.03), margin=1.03), "yumyum-jumbo-pork-nam-tok-dry-th")
    save(to_square(trim(Image.open(SRC + "th_cup_niko.jpg").convert("RGB"), pad=0.03), margin=1.03), "yumyum-cup-tom-saep-isan-th")
    yz = Image.open(SRC + "id_yuzu.webp").convert("RGB").crop((270, 110, 800, 372))
    save(to_square(yz, margin=1.08), "popmie-pokemon-chicken-yuzu-id")
    tr = Image.open(SRC + "id_torimen.webp").convert("RGB").crop((275, 135, 800, 390))
    save(to_square(tr, margin=1.08), "popmie-pokemon-spicy-torimen-id")
    print("v59 posters written to", OUT)


if __name__ == "__main__":
    main()
