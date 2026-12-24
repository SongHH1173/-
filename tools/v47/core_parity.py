# -*- coding: utf-8 -*-
"""v47 코어 패리티 — v8 스냅샷과 ramen-web을 같은 카탈로그로 실행해 비교한다.

v47은 해외 현지 통화 가격 표시를 의도적으로 바꿨기 때문에(일본 엔화 숫자 항목 카드에서
원화 '최저가'가 사라지고, 가격 탭에서 엔화 항목이 빠짐) v8 기준과 grid·price 해시가
달라지는 것이 정상이다. 그 두 표면만 의도된 차이로 제외하고 나머지 109검사를 비교한다.
"""
import io, json, os, sys, time

WEB = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ROOT = os.path.dirname(WEB)
sys.path.insert(0, os.path.join(WEB, "tests"))
import quickjs_parity as Q  # noqa: E402

# v47 의도된 가격 표시 변경으로 달라지는 표면(그리드 카드의 최저가·가격 탭 행 수)
V47_INTENDED = {("initial", "grid"), ("afterTop5", "grid"), ("afterReview", "grid"),
                ("afterApprove", "grid"), ("afterCheer", "grid"), ("afterMemo", "grid"),
                ("afterReport", "grid"), ("afterEnglish", "grid"), ("afterAdmin", "grid"), ("initial", "price"),
                ("afterTop5", "price"), ("afterReview", "price"), ("afterApprove", "price"),
                ("afterCheer", "price"), ("afterMemo", "price"), ("afterReport", "price"),
                ("afterEnglish", "price"), ("afterAdmin", "price")}


def main():
    t0 = time.time()
    ids, btns = Q.page_parts(os.path.join(WEB, "index.html"))
    v8_ids, v8_btns = Q.page_parts(os.path.join(ROOT, "ramen-app", "index.html"))
    v9_src = io.open(os.path.join(WEB, "app.js"), encoding="utf-8").read()
    v8_src = Q.sync_catalog(io.open(os.path.join(ROOT, "tmp2", "v8.script.js"), encoding="utf-8").read(), v9_src)
    v8 = Q.run(v8_src, v8_ids, v8_btns, "v8")
    v9 = Q.run(v9_src, ids, btns, "ramen-web")
    print("v8", round(time.time() - t0, 1), v8.get("steps"))
    print("v9", round(time.time() - t0, 1), v9.get("steps"))
    fails, checks, skipped = [], 0, 0
    for tag in sorted(v8["hashes"]):
        for key in sorted(v8["hashes"][tag]):
            if key in Q.SKIP_HASH_KEYS or (tag, key) in Q.SKIP_TAG_HASH:
                continue
            if (tag, key) in V47_INTENDED:
                skipped += 1
                continue
            checks += 1
            if v8["hashes"][tag][key] != v9["hashes"].get(tag, {}).get(key):
                fails.append("DIFF %s.%s" % (tag, key))
        for key in sorted(v8["counts"][tag]):
            if (tag, key) in V47_INTENDED:
                skipped += 1
                continue
            checks += 1
            if v8["counts"][tag][key] != v9["counts"].get(tag, {}).get(key):
                fails.append("DIFF count %s.%s v8=%r v9=%r" % (tag, key, v8["counts"][tag][key], v9["counts"].get(tag, {}).get(key)))
    for key in sorted(v8["local"]):
        checks += 1
        if v8["local"][key] != v9["local"].get(key):
            fails.append("DIFF local.%s" % key)
    if v8.get("sheetHasReview") != v9.get("sheetHasReview"):
        fails.append("DIFF sheetHasReview")
    bad = [s for s in v9["steps"] if not s.endswith(":ok")]
    if bad:
        fails.extend(bad)
    print("checks", checks, "skipped(v47 intended)", skipped, "fails", len(fails))
    for f in fails[:20]:
        print(f)
    print("RESULT:", "PASS" if not fails else "FAIL")


if __name__ == "__main__":
    main()
