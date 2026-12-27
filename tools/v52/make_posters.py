# -*- coding: utf-8 -*-
"""v52 신규 13종 포스터 변환 (800×800 JPEG q88) → ramen-web/images/<id>.jpg

원본은 각 제조사·판매처·보도자료에서 내려받아 /workspace/tmpv52/cand/ 에 둔 것.
  - 한일 강릉식 얼큰 순두부 우동 : 편의점도감 제품컷(세븐일레븐 공식, 900×900 webp)
  - 한일 파주식 닭칼국수 : 편의점도감 제품컷(세븐일레븐 공식, 900×900 webp)
  - 오뚜기 진라면 약매 소컵 : 이마트 에브리데이 제품컷(720×720 PNG)
  - 야마다이 뉴터치 凄麺 교토 후시미 사케카스 미소 : 야마다이 보도자료 PDF 내장 제품컷(543×447)
  - 야마다이 뉴터치 凄麺 지바 다케오카식 쇼유 : 야마다이 보도자료 PDF 내장 제품컷(612×504)
  - 마루짱 ZUBAAAN! 니니쿠 우마부타 쇼유 3식 : 마루짱 공식 제품컷(821×989)
  - 페야ング 파에야풍 야키소바 : 마루카식품 공식 제품컷(800×800 PNG)
  - 스가키야 아오토가라시 시오 라멘 : 스가키야 공식 제품컷(500×500)
  - 마루짱 소시 누드 스위트 치즈 (미국) : 마루짱 미국 공식 제품컷(800×800 PNG)
  - 마루짱 소시 누드 스파이시 치킨 (미국) : 마루짱 미국 공식 제품컷(800×800 PNG)
  - 인도미 하입 아비스 미 냐멕 조그자 렌당 : 판매처 제품컷(single pack, 1000×1000)
  - 마마 매콤 치킨 코리안 소스 : Lotus's 판매처 제품컷(1000×1000)
  - 통일 拉麵道 도쿠노 돈코츠 풍미 : 만가복(統一) 판매처 제품컷(815×815 PNG)
"""
import os
import numpy as np
from PIL import Image, ImageFilter

SRC = "/workspace/tmpv52/cand/"
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "images")


def flatten(im, bg=(255, 255, 255)):
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        base = Image.new("RGB", im.size, bg)
        base.paste(im, mask=im.split()[3])
        return base
    return im.convert("RGB")


def black_to_white(im, thr=110):
    """보도자료 PDF 내장 컷의 검은 배경(가장자리와 이어진 어두운 픽셀)을 흰색으로 바꾼다."""
    from collections import deque
    a = np.asarray(im.convert("RGB")).copy()
    h, w = a.shape[:2]
    dark = a.astype(int).sum(axis=2) < thr * 3
    seen = np.zeros((h, w), dtype=bool)
    dq = deque()
    for x in range(w):
        for y in (0, h - 1):
            if dark[y, x] and not seen[y, x]:
                seen[y, x] = True; dq.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if dark[y, x] and not seen[y, x]:
                seen[y, x] = True; dq.append((y, x))
    while dq:
        y, x = dq.popleft()
        a[y, x] = (255, 255, 255)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w and dark[ny, nx] and not seen[ny, nx]:
                seen[ny, nx] = True; dq.append((ny, nx))
    return Image.fromarray(a, "RGB")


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
    save(to_square(trim(flatten(Image.open(SRC + "kr_soondubu.webp")))), "hanil-gangneung-soondubu-udon")
    save(to_square(trim(flatten(Image.open(SRC + "kr_paju.webp")))), "hanil-paju-chicken-kalguksu")
    save(to_square(trim(flatten(Image.open(SRC + "kr_jinramen_smallcup.png")))), "ottogi-jin-ramen-slightly-spicy-small-cup")

    # 일본 5종
    save(to_square(trim(black_to_white(Image.open(SRC + "jp_kyoto_p0.png")))), "yamadai-sugomen-kyoto-fushimi-sakekasu-miso")
    save(to_square(trim(black_to_white(Image.open(SRC + "jp_takeoka_p0.png")))), "yamadai-sugomen-chiba-takeoka-shoyu")
    save(to_square(trim(flatten(Image.open(SRC + "jp_zubaan.jpg")))), "maruchan-zubaan-ninniku-uma-buta-shoyu")
    save(to_square(flatten(Image.open(SRC + "jp_peyoung_paella.png")), margin=1.0), "maruka-peyoung-paella-yakisoba")
    save(to_square(trim(flatten(Image.open(SRC + "jp_sugakiya.jpg")))), "sugakiya-shioramen-shinka-ao-togarashi-shio")

    # 해외 5종
    save(to_square(flatten(Image.open(SRC + "us_saucy_sweet_cheese.png")), margin=1.0), "maruchan-saucy-noods-sweet-cheese-us")
    save(to_square(flatten(Image.open(SRC + "us_saucy_spicy_chicken.png")), margin=1.0), "maruchan-saucy-noods-spicy-chicken-us")
    save(to_square(trim(flatten(Image.open(SRC + "id_nyemek_amin.jpg")))), "indomie-hype-abis-nyemek-jogja-rendang-id")
    save(to_square(trim(flatten(Image.open(SRC + "th_mama_korean_chicken.jpg")))), "mama-spicy-chicken-korean-sauce-th")
    save(to_square(trim(flatten(Image.open(SRC + "tw_ramendo_cup.png")))), "unipresident-ramendo-tokunou-tonkotsu-tw")
    print("v52 posters written to", OUT)


if __name__ == "__main__":
    main()
