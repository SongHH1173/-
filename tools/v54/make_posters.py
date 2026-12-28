# -*- coding: utf-8 -*-
"""v54 신규 13종 포스터 변환 (800×800 JPEG q88) → ramen-web/images/<id>.jpg

원본은 각 제조사·판매처·보도자료에서 내려받아 /workspace/tmpv54/cand/ 에 둔 것.
  - 미정당 크림카레 납작당면 : 나왔대(nawhat) 제품컷(370×370) → 800 업스케일
  - 오뚜기 가락생우동 2인 : 메가마트몰 제품컷(960×960)
  - 오뚜기 칼칼한 짬뽕칼제비 2인 : 오뚜기몰 공식 제품컷(750×750)
  - 닛신 컵누들 辛味噌 / 白味噌 / 돈베이 紅生姜天そば : 닛신 공식 제품컷(750×1050)
  - 마루짱 감바레! 수험생 오레노시오 : 동양수산 보도자료 합성컷(970×826) 왼쪽 아래 크롭
  - 명성 잇페이짱 간사이풍 : 명성 공식 제품컷(720×410)
  - 삼양 불닭 타코 : 불닭 미국 공식 제품컷(2000×1565)
  - Jif 피넛버터 : Jif 공식 제품컷(600×600)
  - Jif 패드타이 : Jif 공식 6입 제품컷(3500×3500) → 트림
  - 윰윰 수드덷 2종 : 아지노모토 태국 공식 제품컷(600×600)
"""
import os
import numpy as np
from PIL import Image, ImageFilter

SRC = "/workspace/tmpv54/cand/"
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
    save(to_square(trim(flatten(Image.open(SRC + "kr_mijungdang_cream_curry.jpg")))), "mijungdang-cream-curry-napjak-dangmyeon")
    save(to_square(Image.open(SRC + "kr_garak_udon.jpg").convert("RGB"), margin=1.0), "ottogi-garak-saeng-udon-2p")
    save(to_square(trim(flatten(Image.open(SRC + "kr_jjamppong_kaljebi.jpg")))), "ottogi-kkalkkal-jjamppong-kaljebi-2p")

    # 일본 5종
    save(to_square(trim(flatten(Image.open(SRC + "jp_kuzefuku_curry_udon.jpg")))), "sanyo-kuzefuku-mainichi-dashi-wafu-curry-udon")
    save(to_square(trim(flatten(Image.open(SRC + "jp_shiromiso.png")))), "nissin-cupnoodle-shiromiso")
    save(to_square(trim(flatten(Image.open(SRC + "jp_benishoga.png")))), "nissin-donbei-benishoga-tenso")
    comp = Image.open(SRC + "jp_ganbare4.jpg").convert("RGB")
    save(to_square(trim(comp.crop((0, 425, 545, 826)))), "maruchan-ganbare-jukensei-orenoshio-iriko-yakisoba")
    save(to_square(trim(flatten(Image.open(SRC + "jp_ippei_kansai.jpg")))), "myojo-ippei-chan-kansai-okonomiyaki-yakisoba")

    # 해외 5종
    save(to_square(trim(flatten(Image.open(SRC + "us_buldak_taco.png"))), margin=1.0), "samyang-buldak-taco-us")
    save(to_square(trim(flatten(Image.open(SRC + "us_jif_pb_cup.png")))), "jif-peanut-butter-ramen-us")
    save(to_square(trim(flatten(Image.open(SRC + "us_jif_padthai.jpg"))), margin=1.0), "jif-pad-thai-ramen-us")
    save(to_square(trim(flatten(Image.open(SRC + "th_yum_shrimp.png")))), "yumyum-sooded-scramble-egg-shrimp-dry-th")
    save(to_square(trim(flatten(Image.open(SRC + "th_yum_pork.png")))), "yumyum-sooded-pork-ribs-bbq-dry-th")
    print("v54 posters written to", OUT)


if __name__ == "__main__":
    main()
