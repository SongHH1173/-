# -*- coding: utf-8 -*-
"""v57 신규 15종 포스터 변환 (800×800 JPEG q88) → ramen-web/images/<id>.jpg

원본은 각 제조사·판매처·보도자료·제품 실사에서 내려받아 /workspace/tmpv57/cand/ 에 둔 것.
  - 하림 맛나면 : 메가마트 제품컷(960×960)
  - 더미식 비빔면 맵싹한맛 : 연합뉴스 보도 제품컷(592×758)
  - 오뚜기 옛날 쌀국수 멸치맛·김치맛 : G마켓 제품컷(800×800)에서 각 봉지 크롭
  - GS25 팔도점보도시락 : 한겨레 보도 사진(615×369)에서 제품 부분 크롭
  - 닛신 WAGYUMAFIA ULTRA 라왕 : 닛신식품 공식 제품컷(720×591)
  - サンポー 焼豚ラーメン こってり豚骨推し : サンポー食品 공식 제품컷(1000×1000)
  - 明星 中華三昧タテ型ビッグ 重慶飯店 : 明星食品 공식 제품컷(570×720)
  - 寿がきや 辛めの辛め辛辛魚らーめん : 寿がきや 공식 제품컷(500×500)
  - ローソン 海鮮チゲラーメン : hikaku.fun 수록 로손 제품컷(520×400)
  - 老協珍×一度贊 人蔘雞肉麵 : 바하무트 리뷰 실사(1064×1116)
  - 大師兄 青花椒蛤蠣風味湯麵 : PChome 제품컷(1000×1000)
  - Jif Hot Honey Peanut Butter : Jif 공식 제품컷(3500×3500)에서 컵 크롭
  - Kraft Cheesy Ramen Spicy : Kraft 보도자료 제품컷(1280×720)에서 Spicy 컵 크롭
  - MAMA OK ROSE' High Fiber : Shopee 제품컷(1024×1024)에서 섬유질 봉지 크롭
"""
import os
import numpy as np
from PIL import Image, ImageFilter

SRC = "/workspace/tmpv57/cand/"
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
    # 국내 5종
    save(to_square(trim(Image.open(SRC + "kr_matnamyeon_mega.jpg").convert("RGB"), pad=0.02), margin=1.03), "harim-matnamyeon")
    save(to_square(Image.open(SRC + "kr_maepssak_yna.jpg").convert("RGB").crop((0, 40, 592, 632)), margin=1.04), "themishi-bibimmyeon-maepssak")
    gm = Image.open(SRC + "kr_yetnal_gmarket800.jpg").convert("RGB")
    md = gm.crop((30, 390, 400, 760))
    save(to_square(trim(md, pad=0.02), margin=1.03), "ottogi-old-rice-noodle-anchovy")
    km = gm.crop((415, 390, 678, 653))
    save(to_square(trim(km, pad=0.02), margin=1.03), "ottogi-old-rice-noodle-kimchi")
    jb = Image.open(SRC + "kr_jumbo.jpg").convert("RGB").crop((150, 10, 500, 360))
    save(to_square(jb, margin=1.02), "gs25-paldo-jumbo-dosirak")

    # 일본 5종
    save(to_square(trim(flatten(Image.open(SRC + "jp_wagyu_raoh.png")), pad=0.03), margin=1.03), "nissin-wagyumafia-ultra-raoh-seafood")
    save(to_square(Image.open(SRC + "jp_sanpo.jpg").convert("RGB"), margin=1.0), "sanpo-yakibuta-ramen-kotteri-tonkotsu")
    save(to_square(trim(Image.open(SRC + "jp_myojo_chuka.png").convert("RGB"), pad=0.03), margin=1.03), "myojo-chukazanmai-jukei-hanten-maratanmen")
    save(to_square(Image.open(SRC + "jp_sugakiya.jpg").convert("RGB"), margin=1.0), "sugakiya-karame-no-karame-karakara-uo")
    save(to_square(Image.open(SRC + "jp_lawson_chige.png").convert("RGB").crop((90, 0, 490, 400)), margin=1.02), "lawson-kaisen-chige-ramen")

    # 해외 5종
    save(to_square(Image.open(SRC + "tw_ginseng_bahamut.jpg").convert("RGB"), margin=1.01), "laoxiezhen-ginseng-chicken-noodle-tw")
    save(to_square(Image.open(SRC + "tw_masterspicy.jpg").convert("RGB").crop((50, 30, 950, 930)), margin=1.01), "masterspicy-green-pepper-clam-soup-noodle-tw")
    save(to_square(Image.open(SRC + "us_jif_hothoney.jpg").convert("RGB").crop((200, 1260, 1320, 2380)), margin=1.0), "jif-hot-honey-peanut-butter-noodles-us")
    save(to_square(Image.open(SRC + "us_kraft_big.jpg").convert("RGB").crop((790, 90, 1230, 530)), margin=1.0), "kraft-cheesy-ramen-spicy-us")
    save(to_square(Image.open(SRC + "th_mama_fiber_shopee.jpg").convert("RGB").crop((40, 290, 460, 710)), margin=1.0), "mama-ok-rose-high-fiber-th")
    print("v57 posters written to", OUT)


if __name__ == "__main__":
    main()
