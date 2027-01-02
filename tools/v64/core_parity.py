# -*- coding: utf-8 -*-
"""v64 코어 패리티 (v63 스크립트 승계) — v8 스냅샷과 ramen-web을 같은 카탈로그로 실행해 비교한다.
600종대에서는 두 앱을 한 프로세스에서 돌리면 300초를 넘기므로
  --phase=core    : v8·v9 실행 후 해시·카운트를 JSON으로 저장
  --phase=compare : 저장된 두 결과를 비교 (v47 의도된 가격 표시 차이는 제외)
로 나눠 실행한다.
"""
import io, json, os, sys, time

WEB = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ROOT = os.path.dirname(WEB)
sys.path.insert(0, os.path.join(WEB, "tests"))
import quickjs_parity as Q  # noqa: E402

V47_INTENDED = {("initial", "grid"), ("afterTop5", "grid"), ("afterReview", "grid"),
                ("afterApprove", "grid"), ("afterCheer", "grid"), ("afterMemo", "grid"),
                ("afterReport", "grid"), ("afterEnglish", "grid"), ("afterAdmin", "grid"), ("initial", "price"),
                ("afterTop5", "price"), ("afterReview", "price"), ("afterApprove", "price"),
                ("afterCheer", "price"), ("afterMemo", "price"), ("afterReport", "price"),
                ("afterEnglish", "price"), ("afterAdmin", "price")}
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "parity_v8.json")
OUT9 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "parity_v9.json")


def core():
    ids, btns = Q.page_parts(os.path.join(WEB, "index.html"))
    v8_ids, v8_btns = Q.page_parts(os.path.join(ROOT, "ramen-app", "index.html"))
    v9_src = io.open(os.path.join(WEB, "app.js"), encoding="utf-8").read()
    v8_src = Q.sync_catalog(io.open(os.path.join(ROOT, "tmp2", "v8.script.js"), encoding="utf-8").read(), v9_src)
    t0 = time.time()
    v8 = Q.run(v8_src, v8_ids, v8_btns, "v8")
    json.dump(v8, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)
    print("v8 done", round(time.time() - t0, 1), v8.get("steps"), flush=True)
    v9 = Q.run(v9_src, ids, btns, "ramen-web")
    json.dump(v9, open(OUT9, "w", encoding="utf-8"), ensure_ascii=False)
    print("v9 done", round(time.time() - t0, 1), v9.get("steps"), flush=True)


def compare():
    v8 = json.load(open(OUT, encoding="utf-8"))
    v9 = json.load(open(OUT9, encoding="utf-8"))
    fails, checks, skipped = [], 0, 0
    for tag in sorted(v8["hashes"]):
        for key in sorted(v8["hashes"][tag]):
            if key in Q.SKIP_HASH_KEYS or (tag, key) in Q.SKIP_TAG_HASH:
                continue
            if (tag, key) in V47_INTENDED:
                skipped += 1
                continue
            if key in ("rank", "t5"):  # v62/v63 의도된 변경: 순위 행·TOP 5 행 100g당 지표 칩 추가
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
                fails.append("DIFF count %s.%s" % (tag, key))
    for key in sorted(v8["local"]):
        checks += 1
        if v8["local"][key] != v9["local"].get(key):
            fails.append("DIFF local.%s" % key)
    if v8.get("sheetHasReview") != v9.get("sheetHasReview"):
        fails.append("DIFF sheetHasReview")
    bad = [s for s in v9["steps"] if not s.endswith(":ok")]
    if bad:
        fails.extend(bad)
    print("v8 steps:", ", ".join(v8.get("steps") or []))
    print("v9 steps:", ", ".join(v9.get("steps") or []))
    print("checks", checks, "skipped(v47 intended)", skipped, "fails", len(fails))
    for f in fails[:20]:
        print(f)
    print("RESULT:", "PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "--phase=core":
        core()
    elif mode == "--phase=compare":
        sys.exit(compare())
    else:
        print(__doc__)
