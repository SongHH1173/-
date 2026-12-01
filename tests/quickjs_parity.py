#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""QuickJS + 최소 DOM 셰임으로 v8과 ramen-web을 같은 시나리오로 실행해 비교한다.

  python3 tests/quickjs_parity.py            # v8 vs v9 (로컬 모드) 비교
  python3 tests/quickjs_parity.py --dump     # 결과 JSON 전체 출력
"""
import io, json, os, re, sys, glob
import quickjs

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.dirname(HERE)
ROOT = os.path.dirname(WEB)

SHIM = io.open(os.path.join(HERE, "dom_shim.js"), encoding="utf-8").read()
CASES = io.open(os.path.join(HERE, "cases_local.js"), encoding="utf-8").read()


def page_parts(path):
    html = io.open(path, encoding="utf-8").read()
    # 인라인 <script>/<style> 안의 id="..." 문자열은 실제 요소가 아니다
    html = re.sub(r"<script\b.*?</script>", "", html, flags=re.S | re.I)
    html = re.sub(r"<style\b.*?</style>", "", html, flags=re.S | re.I)
    ids = sorted(set(re.findall(r'\bid="([^"]+)"', html)))
    btns = []
    for m in re.finditer(r"<button\b([^>]*)>", html):
        attrs_txt = m.group(1)
        attrs = {}
        for a in re.finditer(r'([\w:-]+)(?:="([^"]*)")?', attrs_txt):
            attrs[a.group(1)] = a.group(2) if a.group(2) is not None else ""
        if any(k.startswith("data-") for k in attrs):
            btns.append({"tag": "button", "attrs": attrs})
    return ids, btns


def run(app_source, ids, btns, label):
    ctx = quickjs.Context()
    ctx.eval("globalThis.__IDS__ = %s; globalThis.__BTNS__ = %s;" %
             (json.dumps(json.dumps(ids, ensure_ascii=False)),
              json.dumps(json.dumps(btns, ensure_ascii=False))))
    errors = []
    ctx.set_memory_limit(512 * 1024 * 1024)
    ctx.eval(SHIM)
    try:
        ctx.eval(app_source)
    except Exception as e:
        return {"label": label, "error": "app eval: %s" % e, "steps": []}
    try:
        ctx.eval(CASES)
    except Exception as e:
        errors.append("cases: %s" % e)
    try:
        out = json.loads(ctx.get("__RESULT"))
    except Exception as e:
        return {"label": label, "error": "no result: %s (%s)" % (e, errors), "steps": []}
    out["label"] = label
    out["errors"] = errors
    return out


def main():
    dump = "--dump" in sys.argv
    ids, btns = page_parts(os.path.join(WEB, "index.html"))
    v8_ids, v8_btns = page_parts(os.path.join(ROOT, "ramen-app", "index.html"))

    v8_src = io.open(os.path.join(ROOT, "tmp2", "v8.script.js"), encoding="utf-8").read()
    v9_src = io.open(os.path.join(WEB, "app.js"), encoding="utf-8").read()

    v8 = run(v8_src, v8_ids, v8_btns, "v8")
    v9 = run(v9_src, ids, btns, "ramen-web")

    if dump:
        print(json.dumps({"v8": v8, "v9": v9}, ensure_ascii=False, indent=2))

    for r in (v8, v9):
        print("[%s] steps: %s" % (r["label"], ", ".join(r["steps"]) or "(none)"))
        if r.get("error"):
            print("  ERROR:", r["error"])
        if r.get("errors"):
            print("  errors:", r["errors"])
    if v8.get("error") or v9.get("error"):
        print("RESULT: FAIL (execution error)")
        return 1

    fails = 0
    for tag in sorted(v8["hashes"]):
        for key in sorted(v8["hashes"][tag]):
            a = v8["hashes"][tag][key]
            b = v9["hashes"].get(tag, {}).get(key)
            if a != b:
                fails += 1
                print("DIFF %s.%s v8=%s v9=%s" % (tag, key, a, b))
        for key in sorted(v8["counts"][tag]):
            a = v8["counts"][tag][key]
            b = v9["counts"].get(tag, {}).get(key)
            if a != b:
                fails += 1
                print("DIFF %s.%s v8=%r v9=%r" % (tag, key, a, b))
    for key in sorted(v8["local"]):
        a = v8["local"][key]
        b = v9["local"].get(key)
        if a != b:
            fails += 1
            print("DIFF local.%s v8=%r v9=%r" % (key, a, b))
    if v8.get("sheetHasReview") != v9.get("sheetHasReview"):
        fails += 1
        print("DIFF sheetHasReview")

    print()
    print("v8   counts:", json.dumps(v8["counts"], ensure_ascii=False))
    print("v9   counts:", json.dumps(v9["counts"], ensure_ascii=False))
    print("v8   local :", json.dumps(v8["local"], ensure_ascii=False))
    print("v9   local :", json.dumps(v9["local"], ensure_ascii=False))
    bad_steps = [s for s in v9["steps"] if s.endswith(":ok") is False]
    if bad_steps:
        print("v9 failed steps:", bad_steps)
        fails += len(bad_steps)
    if any(s.endswith(":FAIL") or ":FAIL " in s for s in v8["steps"]):
        fails += 1
        print("v8 failed steps:", v8["steps"])
    print()
    print("RESULT:", "PASS (v8 == v9, %d checks)" % (len(v8["hashes"]) * 8 + len(v8["local"])) if fails == 0 else "FAIL (%d diffs)" % fails)
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
