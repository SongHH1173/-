# -*- coding: utf-8 -*-
"""v53 신규 13종 포스터 변환 (800×800 JPEG q88) → ramen-web/images/<id>.jpg

원본은 각 제조사·판매처·보도자료에서 내려받아 /workspace/tmpv53/cand/ 에 둔 것.
  - 오뚜기 LIGHT&JOY 당을 줄인 컵누들 로제맛 : 이마트 에브리데이 제품컷(720×720 PNG)
  - 오뚜기 LIGHT&JOY 당을 줄인 컵누들 매콤찜닭맛 : 이마트 에브리데이 제품컷(720×720 PNG)
  - 한일 진한 사골 떡칼국수 : 편의점도감 제품컷(세븐일레븐 공식, 900×900 webp)
  - 마루짱 감바레! 수험생 이리코 다시 우동 : 동양수산 보도자료 PDF 내장 합성컷(970×826) 왼쪽 위 크롭
  - 마루짱 감바레! 수험생 멘즈쿠리 이리코 다시 쇼유 : 같은 합성컷 오른쪽 위 크롭
  - 에이스콕 타테롱 와카메番長 니니쿠 쇼유 : 에이스콕 공식 제품컷(640×640)
  - 호타테비요리 감수 호타테 차우더 누들 : 패밀리마트 제품컷(600×600)
  - 삿포로이치방 Ramen翡翠 감수 지도리 다시 시오 : 로손 제품컷(520×400, 800 업스케일)
  - 닛신 컵누들 텍사스 BBQ (미국) : 닛신 미국 공식 제품컷(1080×1080)
  - 닛신 컵누들 레몬 페퍼 윙 (미국) : 닛신 미국 공식 제품컷(1080×1080)
  - 마루짱 골드 스파이시 크리미 치킨 (미국) : 마루짱 미국 공식 제품컷(1080×1329)
  - 통일 大補帖 煸薑麻油雞細麵 (대만) : 만가복(統一) 판매처 제품컷(800×800)
  - 인도미 하입 아비스 미 냐멕 방라데세 카리 (인도네시아) : 인도푸드 공식 제품컷(800×400 배너 왼쪽 크롭)
"""
import os
import numpy as np
from PIL import Image, ImageFilter

SRC = "/workspace/tmpv53/cand/"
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
    save(to_square(trim(flatten(Image.open(SRC + "kr_rose.png")))), "ottogi-light-cupnoodle-rose")
    save(to_square(trim(flatten(Image.open(SRC + "kr_jjimdak.png")))), "ottogi-light-cupnoodle-jjimdak")
    save(to_square(trim(flatten(Image.open(SRC + "kr_hotate_2136.webp")))), "hanil-jinhan-sagol-tteokkalguksu")

    # 일본 5종
    comp = Image.open(SRC + "pdf_p0_x41.jpeg").convert("RGB")
    save(to_square(trim(comp.crop((0, 0, 498, 425)))), "maruchan-ganbare-jukensei-iriko-udon")
    save(to_square(trim(comp.crop((502, 0, 970, 425)))), "maruchan-ganbare-jukensei-iriko-shoyu")
    save(to_square(trim(flatten(Image.open(SRC + "jp_wakame.jpg")))), "acecook-tatelong-wakame-bancho-ninniku-shoyu")
    save(to_square(trim(flatten(Image.open(SRC + "jp_hotate.jpg")))), "sanyo-hotate-biyori-hotate-chowder-noodle")
    save(to_square(trim(flatten(Image.open(SRC + "jp_hisui.png")))), "sanyo-sapporo-ichiban-ramen-hisui-jidori-shio")

    # 해외 5종
    save(to_square(flatten(Image.open(SRC + "us_texas.jpg")), margin=1.0), "nissin-cup-noodles-texas-bbq-us")
    save(to_square(flatten(Image.open(SRC + "us_lemon.jpg")), margin=1.0), "nissin-cup-noodles-lemon-pepper-wings-us")
    save(to_square(trim(flatten(Image.open(SRC + "us_gold.webp")))), "maruchan-gold-spicy-creamy-chicken-us")
    save(to_square(flatten(Image.open(SRC + "tw_dabutie.jpg")), margin=1.0), "unipresident-dabutie-bianjiang-mayouji-tw")
    idm = Image.open(SRC + "id_banglahdese.jpg").convert("RGB").crop((0, 0, 400, 400))
    save(to_square(idm, margin=1.0), "indomie-hype-abis-nyemek-banglahdese-kari-id")
    print("v53 posters written to", OUT)


if __name__ == "__main__":
    main()
