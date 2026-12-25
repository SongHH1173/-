# -*- coding: utf-8 -*-
"""v48 신규 12종 포스터 변환 — 실제 제품컷 원본을 흰 바탕 합성·트리밍 후 800×800 JPEG(q88)로 저장.

원본은 각 제조사·판매처의 공식 제품컷을 내려받아 /workspace/tmpv48/raw/ 에 둔 것이다.
  - 노브랜드 X 올디스타코 비리아라면 : 다누리 카탈로그 컷 (600×600)
  - 삼양 큰컵 짜짜로니 : 삼양식품 공식몰 컷(상자+컵 합성)에서 컵 부분 크롭
  - 명성 차루메라컵 쇼텐 도미다시 쇼유 : 명성 공식 컷(닛신 CDN, 554×720 RGBA)
  - 닛신 돈베이 키츠네 소바 / U.F.O. BLACK / BLACK 돈베이 : 닛신 공식 컷(RGBA)
  - 에이스콕 하치야 아사히카와 쇼유 대형 : 에이스콕 공식 보도자료 PDF 내장 컷
  - 마루짱 인스턴트 런치 플레이밍 핫 치킨 / 소시 누드 : 마루짱 미국 공식 컷
  - 닛신 컵누들 캔자스시티 BBQ : 닛신 보도사진에서 오른쪽 컵 크롭
  - 마마 OK 로제 하이 프로틴 / 건오징어 수프맛 : 판매처(Lotus's) 제품컷
"""
import os
import numpy as np
from PIL import Image, ImageFilter

SRC = "/workspace/tmpv48/raw/"
PDFCUT = "/workspace/tmpv48/lrbs_p1_img53.png"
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


JOBS = {
    "nobrand-oldestaco-birria-ramen": ("nobrand_birria.jpg", None),
    "samyang-bigcup-jjajjaroni": ("samyang_jaja.jpg", (10, 310, 350, 600)),
    "myojo-charumera-shotens-taidashi-shoyu": ("myojo_14052.jpg", None),
    "nissin-donbei-kitsune-soba": ("nissin_13997.jpg", None),
    "nissin-u-f-o-black-garimayo-ikasu": ("nissin_14001.jpg", None),
    "nissin-black-donbei-seabura-shoyu-udon": ("nissin_14000.jpg", None),
    "maruchan-instant-lunch-flamin-hot-chicken-us": ("maruchan_flamin.webp", None),
    "maruchan-saucy-noods-spicy-creamy-chicken-us": ("maruchan_saucy.png", None),
    "mama-ok-rose-high-protein-th": ("mama_ok_protein.jpg", None),
    "mama-dried-squid-soup-th": ("mama_squid.jpg", None),
}


def main():
    for rid, (fn, crop) in JOBS.items():
        im = Image.open(SRC + fn)
        if crop:
            im = im.crop(crop)
        to_square(trim(flatten(im))).save(os.path.join(OUT, rid + ".jpg"), "JPEG", quality=88, optimize=True)
    im = flatten(Image.open(PDFCUT))
    to_square(trim(im)).save(os.path.join(OUT, "acecook-hachiya-asahikawa-shoyu-oomori.jpg"), "JPEG", quality=88, optimize=True)
    im = flatten(Image.open(SRC + "kcb_bbq_pr.jpg").crop((1330, 300, 2190, 1160)))
    to_square(im).save(os.path.join(OUT, "nissin-cupnoodles-kansas-city-bbq-us.jpg"), "JPEG", quality=88, optimize=True)
    print("12 posters written to", OUT)


if __name__ == "__main__":
    main()
