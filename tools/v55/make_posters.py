# -*- coding: utf-8 -*-
"""v55 신규 13종 포스터 변환 (800×800 JPEG q88) → ramen-web/images/<id>.jpg

원본은 각 제조사·판매처·보도자료·제품 실사에서 내려받아 /workspace/tmpv55/cand/ 에 둔 것.
  - 오뚜기 진한 장칼제비 2인 : 오뚜기몰 공식 제품컷(750×750)
  - 더미식 장인라면 맵싸한맛 컵 : 하림 보도자료 제품컷(600×879) 컵 부분 크롭
  - 오뚜기 컵누들 짜슐랭 : 오뚜기몰 공식 제품컷(750×750)
  - 패미마루 야사이 탄탄멘 : 패밀리마트 공식 제품컷(600×600)
  - 세븐프리미엄 라유니쿠소바 : 세븐프리미엄 공식 제품컷(400×400) → 800 업스케일
  - 이케모리 소바 구로 카쿠메이 소바 : 제품 실사(쿠프멘 블로그, 1530×800) 크롭
  - 패미마루 준렌 감수 카오리 쇼유 라멘 : 패밀리마트 공식 제품컷(600×600)
  - 로손오리지널 키츠네 우동 50% 증량 : 로손 공식 제품컷(3000×2250) 정사각 크롭
  - 金車漢寶 噶瑪蘭威士忌紅燒牛肉麵 : 보도자료 제품컷(1280×640) 컵 부분 크롭
  - 味丹 双響泡 濃厚蔥醬牛肉湯麵 : 웨이단 공식 제품컷(520×520)
  - Pop Mie 고렝 카베 이조 컵 : 판매처 제품컷(590×590)
  - CJ 오야! 미고랭 아얌 뻐다스 : ASTRO 제품컷(900×900)
  - 維力 素飄香 香菜蘿蔔風味麵 : PChome 제품컷(640×640)
"""
import os
import numpy as np
from PIL import Image, ImageFilter

SRC = "/workspace/tmpv55/cand/"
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


def to_square(im, bg=(255, 255, 255), margin=1.06):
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
    # 국내 3종
    save(to_square(trim(flatten(Image.open(SRC + "kr_kaljebi.jpg")))), "ottogi-jinhan-jang-kaljebi-2p")
    cup = flatten(Image.open(SRC + "kr_mapssa_cup.jpg")).crop((55, 345, 585, 875))
    save(to_square(cup, margin=1.03), "mishi-mapssa-cup")
    save(to_square(trim(flatten(Image.open(SRC + "kr_cupnoodle_jjasullang.jpg")))), "ottogi-cupnoodle-jjasullang")

    # 일본 5종
    save(to_square(Image.open(SRC + "jp_yasai_tantanmen.jpg").convert("RGB"), margin=1.0), "famima-yasai-tantanmen")
    save(to_square(Image.open(SRC + "jp_rayu_soba_pack.jpg").convert("RGB"), margin=1.0), "seven-premium-rayu-niku-soba")
    ike = Image.open(SRC + "jp_ikemori_1.jpg").convert("RGB").crop((230, 0, 1300, 800))
    save(to_square(ike, margin=1.02), "ikemori-kuro-kakumei-soba")
    save(to_square(Image.open(SRC + "jp_junren.jpg").convert("RGB"), margin=1.0), "famima-junren-kaori-shoyu-ramen")
    kit = Image.open(SRC + "jp_kitsune_udon.jpg").convert("RGB").crop((375, 0, 2625, 2250))
    save(to_square(kit, margin=1.0), "lawson-kitsune-udon-150")

    # 해외 5종
    wh = Image.open(SRC + "tw_whisky_1.jpg").convert("RGB").crop((150, 0, 790, 640))
    save(to_square(wh, margin=1.0), "kingcar-kavalan-whisky-beef-noodle-tw")
    save(to_square(trim(flatten(Image.open(SRC + "vedan_7.png")))), "vedan-shuangxiangpao-scallion-beef-noodle-tw")
    save(to_square(Image.open(SRC + "id_popmie_cabeiijo.jpg").convert("RGB"), margin=1.0), "popmie-goreng-cabe-ijo-cup-id")
    save(to_square(trim(flatten(Image.open(SRC + "id_ohya_1.png")))), "cj-ohya-mi-goreng-ayam-pedas-id")
    save(to_square(Image.open(SRC + "tw_coriander.jpg").convert("RGB"), margin=1.0), "weilih-supiaoxiang-coriander-radish-noodle-tw")
    print("v55 posters written to", OUT)


if __name__ == "__main__":
    main()
