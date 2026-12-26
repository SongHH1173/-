# -*- coding: utf-8 -*-
"""v51 신규 13종 포스터 변환 (800×800 JPEG q88) → ramen-web/images/<id>.jpg

원본은 각 제조사·판매처·보도사진에서 내려받아 /workspace/tmpv51/cand/ 에 둔 것.
  - 오뚜기 딥 까르보 진짬뽕 : 다누리 카탈로그 제품컷(530×530)
  - 삼양 맵탱 쿨스파이시 비빔면 김치맛 : 삼양식품 공식 제품컷(장폭 이미지에서 낱개 봉지 크롭)
  - 오뚜기 진라면 약매 큰컵 : 이마트 에브리데이 제품컷(720×720)
  - 에이스콕 오토리요세 NIPPON 3종 : 에이스콕 공식 3종 합성컷(800×300)에서 각 컵 크롭
  - 에이스콕 슈퍼컵 1.5배 시비레 탄탄멘 : 에이스콕 공식 제품컷(640×640)
  - 명성 잇페이짱 요이세 야키소바 대성 홍백마요 합전 : 명성 공식 제품컷(1538×1069 투명 PNG)
  - 닛신 컵누들 윙 스파이시 버팔로 랜치 (미국) : 미국 판매처 제품컷(1920×1920)
  - 닛신 컵누들 윙 갈릭 파르메산 (미국) : 미국 판매처 제품컷(1080×1080)
  - 미 세답 컵 고렝 뻐다스 디나밋 (인도네시아) : 인도네시아 판매처 제품컷(1500×1500)
  - CJ 오야! 미쿠아 아얌 바왕 (인도네시아) : ASTRO 제품컷(900×900)
  - 하오하오 프리미엄 미 트론 사떼 똠 떡 (베트남) : MENA Select 제품컷(265×265 업스케일)
"""
import os
import numpy as np
from PIL import Image, ImageFilter

SRC = "/workspace/tmpv51/cand/"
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
    save(to_square(trim(flatten(Image.open(SRC + "kr_karbonara_danuri.png")))), "ottogi-deep-carbonara-jin-jjamppong")
    bag = Image.open(SRC + "kr_mapteng_kimchi.jpg").convert("RGB").crop((100, 720, 505, 1250))
    save(to_square(bag), "samyang-maepteng-cool-spicy-bibim-kimchi")
    save(to_square(flatten(Image.open(SRC + "kr_jinramen_shop.png"))), "ottogi-jin-ramen-slightly-spicy-big-cup")

    # 일본 5종 — NIPPON 3종은 공식 합성컷에서 컵별 크롭
    hero = Image.open(SRC + "jp_nippon_hero.jpg").convert("RGB")
    for x0, x1, rid in [(12, 256, "acecook-otoriyose-nippon-hanasaki-crab-shoyu"),
                        (276, 522, "acecook-otoriyose-nippon-ise-ebi-miso"),
                        (544, 788, "acecook-otoriyose-nippon-oma-tuna-shio")]:
        save(to_square(hero.crop((x0, 0, x1, 300))), rid)
    save(to_square(Image.open(SRC + "jp_supercup_tantan.jpg").convert("RGB")), "acecook-supercup-1-5-shibire-tantanmen")
    save(to_square(flatten(Image.open(SRC + "jp_ippei_kohaku.png"))), "myojo-ippei-chan-omori-kohaku-mayo")

    # 해외 5종
    save(to_square(flatten(Image.open(SRC + "us_wings_203.webp"))), "nissin-cup-noodles-wings-spicy-buffalo-ranch-us")
    save(to_square(Image.open(SRC + "us_wings_parm.webp").convert("RGB"), margin=1.0), "nissin-cup-noodles-wings-garlic-parmesan-us")
    save(to_square(Image.open(SRC + "id_dinamit_lazada.png").convert("RGB"), margin=1.0), "mie-sedaap-cup-goreng-pedas-dinamit-id")
    save(to_square(trim(flatten(Image.open(SRC + "id_ohya_ayam.png")))), "cj-ohya-mi-kuah-ayam-bawang-id")
    save(to_square(Image.open(SRC + "vn_haohao_tomtac.png").convert("RGB"), margin=1.03), "haohao-premium-mi-tron-sa-te-tom-tac-vn")
    print("v51 posters written to", OUT)


if __name__ == "__main__":
    main()
