# -*- coding: utf-8 -*-
"""v58 신규 14종 포스터 변환 (800×800 JPEG q88) → ramen-web/images/<id>.jpg

원본은 각 제조사·판매처·보도자료·제품 실사에서 내려받아 /workspace/tmpv58/cand/ 에 둔 것.
  - 오뚜기 오라면 : 온라인 판매처 제품 실사(1000×1000)
  - 오뚜기 짜장면 : 메가마트 제품컷(960×960)
  - 오뚜기 오동통면 용기 : 온라인 판매처 제품 실사(1000×1000)
  - 오뚜기 스낵면 컵 : 오뚜기몰 상세 제품컷(750×750)
  - 일본 5종 : 세븐일레븐 공식 7프리미엄 제품컷(640×480)에서 컵 부분 크롭
  - ARIH Doenjang Butter : Weee 판매처 제품컷(1920×1920)
  - Sun Noodle Jiro : Sun Noodle 공식 제품컷(1800×1451, 검은 배경)
  - Nissin Thai Signature Pad Kaphrao : 닛신 태국 공식 제품컷(1080×1080)
  - 乖乖×台酒 5香鐵板風味乾麵 : TVBS 보도 제품 사진(1200×675)에서碗 부분 크롭
  - MAMA Cup Tom Saep : TOPS 판매처 제품컷(800×800)
"""
import os
import numpy as np
from PIL import Image, ImageFilter

SRC = "/workspace/tmpv58/cand/"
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


def bright_bbox(im, thr=28):
    a = np.asarray(im.convert("L"))
    ys, xs = np.where(a > thr)
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def main():
    # 국내 4종
    save(to_square(trim(Image.open(SRC + "kr2/ora_5.jpg").convert("RGB"), pad=0.02), margin=1.03), "ottogi-oramyeon")
    save(to_square(trim(Image.open(SRC + "kr/jjajang_mega.jpg").convert("RGB"), pad=0.02), margin=1.03), "ottogi-jjajangmyeon")
    save(to_square(Image.open(SRC + "kr2/odong_0.jpg").convert("RGB"), margin=1.0), "ottogi-odongtongmyeon-cup")
    save(to_square(Image.open(SRC + "kr2/1782267439181yuFjv.1ib36bgvughgl.jpg").convert("RGB"), margin=1.0), "ottogi-snackmyeon-cup")

    # 일본 5종 (640×480 세븐일레븐 공식컷에서 컵 부분 크롭)
    im = Image.open(SRC + "jp/iida.jpg").convert("RGB").crop((58, 92, 328, 288))
    save(to_square(im, margin=1.03), "seven-premium-iidashoten-wantan-shoyu")
    im = Image.open(SRC + "jp/mouko.jpg").convert("RGB").crop((130, 18, 505, 452))
    save(to_square(im, margin=1.0), "seven-premium-moukotanmen-nakamoto-karashibi-miso")
    im = Image.open(SRC + "jp/santoka.jpg").convert("RGB").crop((68, 62, 332, 268))
    save(to_square(im, margin=1.03), "seven-premium-santoka-asahikawa-tonkotsu-shio")
    im = Image.open(SRC + "jp/ippudo.jpg").convert("RGB").crop((68, 58, 334, 262))
    save(to_square(im, margin=1.03), "seven-premium-ippudo-akamaru-shinmi")
    im = Image.open(SRC + "jp/sumire.jpg").convert("RGB").crop((68, 32, 336, 262))
    save(to_square(im, margin=1.03), "seven-premium-sumire-sapporo-nokomiso")

    # 해외 5종
    save(to_square(Image.open(SRC + "ov/arih_doenjang.jpg").convert("RGB"), margin=1.0), "arih-modern-noodle-doenjang-butter-us")
    sn = Image.open(SRC + "ov/sunnoodle_jiro.webp").convert("RGB")
    l, t, r, b = bright_bbox(sn)
    cx, cy = (l + r) // 2, (t + b) // 2
    side = int(max(r - l, b - t) * 1.08)
    hl = max(0, min(sn.size[0] - side, cx - side // 2))
    ht = max(0, min(sn.size[1] - side, cy - side // 2))
    save(to_square(sn.crop((hl, ht, hl + side, ht + side)), bg=(0, 0, 0), margin=1.0), "sun-noodle-jiro-style-garlic-shoyu-us")
    save(to_square(flatten(Image.open(SRC + "ov/th_kaphrao.png")), margin=1.0), "nissin-thai-signature-spicy-basil-dry-th")
    tw = Image.open(SRC + "ov/tw_tvbs.jpg").convert("RGB").crop((50, 92, 585, 572))
    save(to_square(tw, margin=1.02), "kuaikuai-ttl-wuxiang-teppan-dry-noodle-tw")
    save(to_square(Image.open(SRC + "ov/th_mama_tomsaep_tops.jpg").convert("RGB"), margin=1.0), "mama-cup-tom-saep-th")
    print("v58 posters written to", OUT)


if __name__ == "__main__":
    main()
