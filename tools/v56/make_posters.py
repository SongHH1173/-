# -*- coding: utf-8 -*-
"""v56 신규 12종 포스터 변환 (800×800 JPEG q88) → ramen-web/images/<id>.jpg

원본은 각 제조사·판매처·보도자료·제품 실사에서 내려받아 /workspace/tmpv56/cand/ 에 둔 것.
  - CU 치트키 진한멸치칼국수 : BGF리테일 보도사진(에투데이, 1000×651)에서 손에 든 컵 부분 크롭
  - 세븐셀렉트 오징어 얼라이브 매콤볶음면 : 제품 실사 컷(리뷰 블로그, 700×466 webp)
  - GS25 틈새비김면 : GS리테일 보도 제품컷(현대경제신문, 600×525) 네 제품 중 오른쪽 아래 부분 크롭
  - 7프리미엄 中華蕎麦とみ田 감수 豚まぜそば : 세븐일레븐 공식 제품컷(640×480)
  - すみれオールスターズ ムラナカの一杯 味噌ラーメン : 제품 실사(캡프멘 리뷰, 1530×800) 크롭
  - 7프리미엄 にんにく醤油まぜそば : 세븐일레븐 공식 제품컷(640×480)
  - マルちゃん 田中商店 辛オニ濃厚豚骨 : 제품 실사(캡프멘 리뷰, 1530×800) 크롭
  - 농심 Bowl Noodle 2종 : 농심 미국 공식 제품컷(1500×1500)
  - 維力 杯麵 清燉牛肉風味 · 味丹 隨緣 麻奶鍋湯麵 · 維力 杯麵 酸辣蝦風味 : 全聯 제품컷
"""
import os
import numpy as np
from PIL import Image, ImageFilter

SRC = "/workspace/tmpv56/cand/"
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
    # 국내 3종
    ck = Image.open(SRC + "ck_etoday.jpg").convert("RGB").crop((540, 290, 890, 640))
    save(to_square(ck, margin=1.02), "cu-cheatkey-myeolchi-kalguksu")
    sq = flatten(Image.open(SRC + "kr_squid.webp"))
    sq = trim(sq, pad=0.02)
    w, h = sq.size
    # 워터마크(오른쪽 아래)를 피하려고 왼쪽 위 기준 정사각 크롭
    side = min(w, h)
    sq = sq.crop((0, 0, side, side))
    save(to_square(sq, margin=1.02), "seven-select-squid-alive-bokkeum-myeon")
    te = Image.open(SRC + "teum_finomy.jpg").convert("RGB").crop((300, 250, 600, 525))
    save(to_square(te, margin=1.02), "gs25-teumsae-bigim-myeon")

    # 일본 5종
    save(to_square(trim(flatten(Image.open(SRC + "jp_tomita.jpg")))), "seven-premium-tomita-buta-mazesoba")
    sm = Image.open(SRC + "jp_sumire.jpg").convert("RGB").crop((470, 20, 1170, 720))
    save(to_square(sm, margin=1.0), "seven-premium-sumire-allstars-miso")
    save(to_square(trim(flatten(Image.open(SRC + "jp_ninniku.jpg")))), "seven-premium-ninniku-shoyu-mazesoba")
    tn = Image.open(SRC + "jp_tanaka.jpg").convert("RGB").crop((580, 40, 1180, 640))
    save(to_square(tn, margin=1.0), "maruchan-tanakashoten-karaoni-tonkotsu")

    # 해외 4종
    save(to_square(Image.open(SRC + "us_chipotle.jpg").convert("RGB"), margin=1.0), "nongshim-bowl-noodle-chipotle-shrimp-us")
    save(to_square(Image.open(SRC + "us_cheese.jpg").convert("RGB"), margin=1.0), "nongshim-bowl-noodle-spicy-cheese-us")
    save(to_square(Image.open(SRC + "tw_vit.jpg").convert("RGB"), margin=1.0), "weilih-cup-noodle-stewed-beef-tw")
    save(to_square(Image.open(SRC + "tw_vedan.jpg").convert("RGB"), margin=1.0), "vedan-suiyuan-mala-milk-hotpot-noodle-tw")
    save(to_square(Image.open(SRC + "tw_shrimp.jpg").convert("RGB"), margin=1.0), "weilih-cup-noodle-hot-sour-shrimp-tw")
    print("v56 posters written to", OUT)


if __name__ == "__main__":
    main()
