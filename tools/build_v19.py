# -*- coding: utf-8 -*-
"""v19: 206 -> 300. v19_data.py 데이터로 app.js / i18n.js / seed.sql 조각을 만든다.

사용:
  python3 tools/build_v19.py gen     # build/v19/*.txt 생성 (검토용)
  python3 tools/build_v19.py apply   # ramen-web 파일에 실제 삽입
"""
import importlib.util, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
spec = importlib.util.spec_from_file_location("v19", os.path.join(HERE, "v19_data.py"))
V = importlib.util.module_from_spec(spec)
spec.loader.exec_module(V)
ITEMS = V.ITEMS

BRAND_EN = {"농심": "Nongshim", "오뚜기": "Ottogi", "삼양": "Samyang", "팔도": "Paldo",
            "GS25": "GS25", "하림": "Harim"}
PROF = {
 "beef":   dict(salt=4, savor=4, nutty=3, sweet=2, body=4, noodle=3, arom=2),
 "seafood":dict(salt=4, savor=4, nutty=2, sweet=1, body=4, noodle=3, arom=3),
 "kimchi": dict(salt=4, savor=3, nutty=2, sweet=1, body=4, noodle=3, arom=4),
 "udon":   dict(salt=3, savor=4, nutty=3, sweet=2, body=3, noodle=4, arom=2),
 "clear":  dict(salt=3, savor=4, nutty=2, sweet=1, body=3, noodle=3, arom=2),
 "jjajang":dict(salt=4, savor=5, nutty=4, sweet=4, body=4, noodle=4, arom=2),
 "stir":   dict(salt=3, savor=3, nutty=2, sweet=4, body=3, noodle=4, arom=3),
 "bibim":  dict(salt=3, savor=3, nutty=2, sweet=4, body=3, noodle=3, arom=3),
 "curry":  dict(salt=4, savor=4, nutty=3, sweet=3, body=4, noodle=3, arom=2),
 "pasta":  dict(salt=3, savor=4, nutty=3, sweet=2, body=4, noodle=4, arom=3),
 "cold":   dict(salt=3, savor=3, nutty=2, sweet=4, body=3, noodle=4, arom=2),
 "rice":   dict(salt=3, savor=3, nutty=1, sweet=1, body=2, noodle=3, arom=2),
 "chicken":dict(salt=4, savor=4, nutty=3, sweet=2, body=4, noodle=3, arom=2),
}
NAMES = ["면치기장인","야식탐험가","국물파","컵라면러","자취요리사","매운맛연구소","가성비헌터",
         "신상헌터","해물러버","치즈한장","비빔면덕후","아이엄마","위가약한사람","캠핑요리사",
         "파스타러","숙취엔라면","면요리연구가","편의점단골","혼밥러","밤참러","라면일기",
         "맵찜이","주말요리사","국물한모금"]
# (ko, en, s, sp_delta, cond)
TPL = {
 "soup": [
  ("국물이 진해서 마지막 한 숟가락까지 먹게 돼요.","The broth is deep enough that I finish every spoonful.",5,0,"any"),
  ("면이 적당히 불어서 좋아요. 계란 하나 넣으면 더 좋아져요.","The noodle softens just right; an egg makes it better.",4,0,"any"),
  ("나트륨이 높은 편이라 국물은 반만 먹습니다.","Sodium runs high, so I drink only half the broth.",4,-1,"any"),
  ("건더기가 생각보다 넉넉해서 좋았어요.","More topping than I expected.",4,0,"any"),
  ("매운맛이 은근히 올라와서 물을 옆에 두고 먹어요.","The heat builds quietly; I keep water nearby.",4,1,"hot"),
  ("가격 생각하면 자주 사게 되는 맛이에요.","For the price, I keep coming back.",4,0,"any"),
  ("면이 조금 빨리 불어서 빨리 먹어야 해요.","The noodle softens fast, so eat it quickly.",3,0,"any"),
  ("숙취 있는 아침에 딱이에요. 속이 좀 편해져요.","Just right the morning after; it settles the stomach.",5,-1,"any"),
  ("파나 청양고추를 조금 더 넣으면 훨씬 좋아요.","A little extra scallion or cheongyang chili lifts it.",4,0,"any"),
  ("한 끼로는 양이 살짝 아쉬워요. 밥을 조금 말았어요.","A bit light for a meal; I added some rice.",3,0,"any"),
  ("맵지 않아서 아이도 같이 먹었어요.","Not spicy, so my kid ate it too.",4,-1,"mild"),
 ],
 "stir": [
  ("물 버리는 선이 있어서 조리하기 편해요.","The drain line makes it easy to cook.",5,0,"any"),
  ("소스가 진해서 면에 잘 붙어요.","Thick sauce that clings to the noodles.",5,0,"any"),
  ("매운맛이 강해서 우유를 같이 마셨어요.","Hot enough that I needed milk.",4,1,"hot"),
  ("치즈 한 장 올리면 매운맛이 확 줄어요.","A slice of cheese cuts the heat fast.",4,0,"any"),
  ("양이 적어서 간식으로 먹기 좋아요.","Small enough for a snack.",4,0,"any"),
  ("면이 쫄깃해서 볶아도 잘 안 끊어져요.","Springy noodles hold up to the stir-fry.",5,0,"any"),
  ("단맛 뒤에 매운맛이 오는 게 중독적이에요.","Sweetness then heat — it is addictive.",5,1,"any"),
  ("큰컵이라 한 끼로 충분했어요.","The big cup was enough for a meal.",4,0,"any"),
  ("소스가 조금 짜서 다 넣지 않았어요.","The sauce is a bit salty, so I used less.",3,0,"any"),
  ("계란 노른자를 넣으면 훨씬 부드러워져요.","An egg yolk makes it much creamier.",4,0,"any"),
 ],
 "mix": [
  ("비비는 재미가 있어요. 소스 양 조절이 중요해요.","Tossing it is half the fun; sauce amount matters.",5,0,"any"),
  ("새콤달콤해서 여름에 생각나는 맛이에요.","Sweet and sour — a taste I crave in summer.",5,0,"any"),
  ("찬물에 헹구면 면이 더 쫄깃해져요.","A cold rinse makes the noodle chewier.",4,0,"any"),
  ("매운맛은 생각보다 약해요.","Less heat than I expected.",4,-1,"mild"),
  ("고추장을 조금 더 넣으면 딱 좋아요.","A little more gochujang makes it right.",4,0,"any"),
  ("양이 많아서 두 번에 나눠 먹었어요.","So much that I split it into two sittings.",4,0,"any"),
  ("김가루나 참기름을 더하면 고소함이 올라가요.","Seaweed or sesame oil deepens the nuttiness.",4,0,"any"),
  ("면이 불기 전에 빨리 비벼야 해요.","Toss it fast before the noodle softens.",3,0,"any"),
  ("밥에 얹어 먹어도 맛있어요.","Good over rice too.",4,0,"any"),
  ("한 번 먹으면 다음 날 또 생각나요.","I think about it again the next day.",5,0,"any"),
 ],
 "jjajang": [
  ("물 조절만 잘하면 진짜 짜장 같아요.","Nail the water and it tastes like real jjajang.",5,0,"any"),
  ("춘장 향이 진하고 달큰해요.","Deep chunjang aroma, sweet and savoury.",5,0,"any"),
  ("감자와 양파 건더기가 씹혀서 좋아요.","Potato and onion give it something to chew.",4,0,"any"),
  ("밥에 얹어 먹으면 두 그릇이에요.","Over rice it becomes two bowls.",5,0,"any"),
  ("면이 굵어서 호불호가 갈릴 수 있어요.","The thick noodle will divide people.",3,0,"any"),
  ("매운맛이 거의 없어서 아이도 잘 먹어요.","Almost no heat, so my kid eats it.",4,-1,"mild"),
  ("소스가 조금 달아서 물을 조금 덜 넣었어요.","A bit sweet, so I used less water.",3,0,"any"),
  ("파와 계란을 곁들이면 훨씬 좋아요.","Scallion and egg make it much better.",4,0,"any"),
  ("나트륨이 낮은 편이라 부담이 덜해요.","Sodium is on the low side, easier to justify.",4,0,"any"),
  ("한 끼로 충분히 든든해요.","Properly filling for a meal.",5,0,"any"),
 ],
}

def esc(s):
    return str(s).replace("\\", "\\\\").replace('"', '\\"')

def taste(it):
    p = PROF[it[12]]
    return dict(heat=it[13], salt=p["salt"], savor=p["savor"], nutty=p["nutty"],
                sweet=p["sweet"], body=p["body"], noodle=p["noodle"], arom=p["arom"])

def facts_ko(it):
    w, kcal, na = it[6], it[7], it[8]
    s = ""
    if w: s += "%gg" % w
    if kcal: s += (" " if s else "") + "%dkcal" % kcal
    if na: s += ("·" if s else "") + "나트륨 %smg" % format(na, ",")
    return s.strip()

def facts_en(it):
    w, kcal, na = it[6], it[7], it[8]
    parts = []
    if w: parts.append(("%g g" % w))
    if kcal: parts.append("%d kcal" % kcal)
    if na: parts.append("%s mg sodium" % format(na, ","))
    return ", ".join(parts)

def fmt_ko(it):
    return "%gg" % it[6] if it[6] else ""

def review_lines(it, idx):
    cat = it[4]
    pool = TPL[cat]
    heat = it[13]
    ok = [t for t in pool if t[4] == "any" or (t[4] == "hot" and heat >= 4) or (t[4] == "mild" and heat <= 2)]
    out = []
    for k in range(3):
        t = ok[(idx * 3 + k * 5 + k) % len(ok)]
        out.append(t)
    # 중복 방지
    seen = set()
    uniq = []
    for t in out:
        if t[0] in seen:
            for cand in ok:
                if cand[0] not in seen:
                    t = cand; break
        seen.add(t[0]); uniq.append(t)
    return uniq

def gen_js():
    lines = []
    for idx, it in enumerate(ITEMS):
        (rid, ko, en, brand, cat, fmt, w, kcal, na, pbag, pcup, tone, prof, heat,
         tr, t1ko, t1en, dko, den) = it
        t = taste(it)
        p2ko, p2en = (("봉지면이라 국물 양을 조절할 수 있다", "A bag noodle, so you control the broth")
                      if fmt == "bag" else
                      ("큰컵이라 면과 건더기가 넉넉하다", "A big cup with more noodle and topping") if w and w >= 95 else
                      ("컵 하나로 바로 끓인다", "One cup, no pot needed"))
        fko = facts_ko(it)
        fen = facts_en(it)
        price_txt_ko = ""
        if pcup: price_txt_ko = ", 편의점 기준 %s원" % format(pcup, ",")
        elif pbag: price_txt_ko = ", 편의점 기준 %s원" % format(pbag, ",")
        dko_full = dko + ((" " + fko) if fko else "") + price_txt_ko + "."
        den_full = den + ((" " + fen) if fen else "") + "."
        revs = review_lines(it, idx)
        rjs = []
        for k, (rko, ren, s, dsp, cond) in enumerate(revs):
            sp = max(1, min(5, heat + dsp))
            u = NAMES[(idx * 3 + k) % len(NAMES)]
            rjs.append('      {u:"%s", s:%d, sp:%d, t:{ko:"%s",en:"%s"}}' % (esc(u), s, sp, esc(rko), esc(ren)))
        taste_s = ", ".join("%s: %d" % (k, t[k]) for k in ["heat","salt","savor","nutty","sweet","body","noodle","arom"])
        fmts = '["bag"]' if fmt == "bag" else '["cup"]'
        lines.append(
'  {\n'
'    id:"%s", name:{ko:"%s",en:"%s"}, brand:{ko:"%s",en:"%s"},\n'
'    cat:"%s", formats:%s,\n'
'    tone:"%s",\n'
'    taste:{%s},\n'
'    price:{bag:%s, cup:%s},\n'
'    desc:{ko:"%s",\n'
'          en:"%s"},\n'
'    points:{\n'
'      ko:["%s","%s","%s"],\n'
'      en:["%s","%s","%s"]},\n'
'    reviews:[\n%s\n    ]\n'
'  },' % (
            rid, esc(ko), esc(en), esc(brand), BRAND_EN[brand], cat, fmts, tone, taste_s,
            ("null" if not pbag else pbag), ("null" if not pcup else pcup),
            esc(dko_full), esc(den_full),
            esc(t1ko), esc(p2ko), esc(fko), esc(t1en), esc(p2en), esc(fen),
            ",\n".join(rjs)))
    text = "\n".join(lines)
    # 마지막 항목의 쉼표를 없앤다 (배열 닫기 전)
    text = text.rstrip()
    assert text.endswith("},")
    text = text[:-1]
    return text + "\n"

def gen_i18n():
    out = []
    for it in ITEMS:
        tr = it[14]
        out.append('    "%s":{zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"},' %
                   (it[0], esc(tr[0]), esc(tr[1]), esc(tr[2]), esc(tr[3]), esc(tr[4])))
    out[-1] = out[-1][:-1]
    return "\n".join(out) + "\n"

def rm(x):
    return "$rm$%s$rm$" % x

def gen_seed(start_sort=207):
    rows = []
    for idx, it in enumerate(ITEMS):
        (rid, ko, en, brand, cat, fmt, w, kcal, na, pbag, pcup, tone, prof, heat,
         tr, t1ko, t1en, dko, den) = it
        p2ko, p2en = (("봉지면이라 국물 양을 조절할 수 있다", "A bag noodle, so you control the broth")
                      if fmt == "bag" else
                      ("큰컵이라 면과 건더기가 넉넉하다", "A big cup with more noodle and topping") if w and w >= 95 else
                      ("컵 하나로 바로 끓인다", "One cup, no pot needed"))
        fko = facts_ko(it); fen = facts_en(it)
        price_txt_ko = ""
        if pcup: price_txt_ko = ", 편의점 기준 %s원" % format(pcup, ",")
        elif pbag: price_txt_ko = ", 편의점 기준 %s원" % format(pbag, ",")
        dko_full = dko + ((" " + fko) if fko else "") + price_txt_ko + "."
        den_full = den + ((" " + fen) if fen else "") + "."
        revs = review_lines(it, idx)
        rl = []
        for k, (rko, ren, s, dsp, cond) in enumerate(revs):
            sp = max(1, min(5, heat + dsp))
            u = NAMES[(idx * 3 + k) % len(NAMES)]
            rl.append({"u": u, "s": s, "sp": sp, "t": {"ko": rko, "en": ren}})
        t = taste(it)
        vals = [rm(rid), rm(ko), rm(en), rm(brand), rm(BRAND_EN[brand]), rm(cat),
                "'{%s}'" % ("bag" if fmt == "bag" else "cup"), "null", "null", "null", rm(tone),
                "%s::jsonb" % rm(json.dumps(t)),
                "%s::jsonb" % rm(json.dumps({"bag": pbag, "cup": pcup})),
                rm(dko_full), rm(den_full),
                "%s::jsonb" % rm(json.dumps({"ko": [t1ko, p2ko, fko], "en": [t1en, p2en, fen]}, ensure_ascii=False)),
                "%s::jsonb" % rm(json.dumps(rl, ensure_ascii=False)),
                "null", "'seed'", str(start_sort + idx)]
        rows.append("insert into public.ramen_items (id,name_ko,name_en,brand_ko,brand_en,cat,formats,poster_url,poster_from,poster_fit,tone,taste,price,desc_ko,desc_en,points,reviews_seed,released_at,source,sort_no) values (" + ", ".join(vals) + ")\n  on conflict (id) do nothing;")
    return "\n".join(rows) + "\n"

def apply():
    app = open(os.path.join(WEB, "app.js"), encoding="utf-8").read()
    # 이미 적용됐는지 확인
    if '"%s"' % ITEMS[0][0] in app or "id:\"%s\"" % ITEMS[0][0] in app:
        raise SystemExit("already applied")
    js = gen_js()
    marker = "\n];\n/* =========================================================\n   단종·재출시 청원 데이터"
    assert app.count(marker) == 1, app.count(marker)
    app = app.replace(marker, ",\n" + js + "];\n/* =========================================================\n   단종·재출시 청원 데이터")
    open(os.path.join(WEB, "app.js"), "w", encoding="utf-8").write(app)

    i18 = open(os.path.join(WEB, "i18n.js"), encoding="utf-8").read()
    tail = "es:\"Ottogi fideos al curry vaso\"}\n  },\n  brands: {"
    assert i18.count(tail) == 1
    i18 = i18.replace(tail, "es:\"Ottogi fideos al curry vaso\"},\n" + gen_i18n() + "  },\n  brands: {")
    open(os.path.join(WEB, "i18n.js"), "w", encoding="utf-8").write(i18)

    seed = open(os.path.join(WEB, "supabase/seed.sql"), encoding="utf-8").read()
    seed = seed.replace("-- 라면도감 · Ramen Dex — 기본 206종 시드", "-- 라면도감 · Ramen Dex — 기본 300종 시드")
    seed = seed.replace("-- 확인: 206종이 들어갔는지", "-- 확인: 300종이 들어갔는지")
    marker2 = "\ncommit;\n"
    assert seed.count(marker2) == 1
    seed = seed.replace(marker2, "\n" + gen_seed() + "\ncommit;\n")
    open(os.path.join(WEB, "supabase/seed.sql"), "w", encoding="utf-8").write(seed)
    print("applied", len(ITEMS))

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "gen"
    if cmd == "gen":
        out = os.path.join(WEB, "build", "v19")
        os.makedirs(out, exist_ok=True)
        open(os.path.join(out, "app_entries.js"), "w", encoding="utf-8").write(gen_js())
        open(os.path.join(out, "i18n_names.js"), "w", encoding="utf-8").write(gen_i18n())
        open(os.path.join(out, "seed_rows.sql"), "w", encoding="utf-8").write(gen_seed())
        print("generated", len(ITEMS))
    elif cmd == "apply":
        apply()
