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
WEB_CASES = io.open(os.path.join(HERE, "cases_web.js"), encoding="utf-8").read()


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
    ctx.set_memory_limit(2048 * 1024 * 1024)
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


def run_web_extra(app_source, ids, btns, label, i18n_source=""):
    """ramen-web에만 있는 v11 기능(간편 제보·관리자 편집·피드백)을 로컬 모드로 점검한다."""
    ctx = quickjs.Context()
    ctx.eval("globalThis.__IDS__ = %s; globalThis.__BTNS__ = %s;" %
             (json.dumps(json.dumps(ids, ensure_ascii=False)),
              json.dumps(json.dumps(btns, ensure_ascii=False))))
    ctx.set_memory_limit(2048 * 1024 * 1024)
    ctx.eval(SHIM)
    if i18n_source:
        try:
            ctx.eval(i18n_source)
        except Exception as e:
            return {"label": label, "error": "i18n eval: %s" % e, "steps": []}
    try:
        ctx.eval(app_source)
    except Exception as e:
        return {"label": label, "error": "app eval: %s" % e, "steps": []}
    try:
        ctx.eval(WEB_CASES)
    except Exception as e:
        return {"label": label, "error": "cases_web: %s" % e, "steps": []}
    try:
        out = json.loads(ctx.get("__RESULT2"))
    except Exception as e:
        return {"label": label, "error": "no result: %s" % e, "steps": []}
    out["label"] = label
    return out


def take_const(src, name):
    """소스에서 `const NAME = [ ... ];` 블록 문자열을 잘라낸다."""
    head = "const %s = [" % name
    i = src.index(head)
    j = src.index("\n];", i) + len("\n];")
    return src[i:j]


def sync_catalog(v8_src, v9_src):
    """v8 스냅샷에 v9의 RAMEN/DISC 배열을 그대로 심는다.

    이 스크립트가 비교하려는 것은 '같은 데이터에서 두 빌드가 같은 화면·같은 상태를
    만드는가'이다. ramen-web 카탈로그는 계속 늘어나므로(현재 124종) v8 스냅샷의
    배열과 곧바로 비교하면 데이터 차이가 곧 diff가 되어 의미가 없다. 그래서 두 빌드의
    동작 차이만 남도록 카탈로그를 맞춰 놓고 돌린다.
    """
    for name in ("RAMEN", "DISC"):
        try:
            v8_src = v8_src.replace(take_const(v8_src, name), take_const(v9_src, name), 1)
        except ValueError:
            pass
    return v8_src


# v9의 상세 시트는 v8 스냅샷 이후 추가된 '구매처 바로가기' 링크를 포함한다.
# 데이터/동작 비교와 무관한 알려진 차이라 해시 비교에서 제외한다.
# 'admin'은 v11에서 검수 화면을 탭(검수·도감 편집·피드백)과 편집기로 다시 만든 화면이라
# 마크업이 다른 것이 정상이다. 그 화면이 만들어 내는 결과(badge·grid·local)는 계속 비교하고,
# v11 전용 동작은 tests/cases_web.js 에서 따로 검증한다.
SKIP_HASH_KEYS = {"sheet", "admin"}

# v10부터 영어 모드의 구매 링크는 국내 몰이 아니라 Amazon·Yamibuy·YesStyle로 바뀐다.
# 그래서 영어 전환 뒤의 목록·가격 화면은 v8과 다른 것이 정상이다.
SKIP_TAG_HASH = {("afterEnglish", "grid"), ("afterEnglish", "price")}


def main():
    dump = "--dump" in sys.argv
    ids, btns = page_parts(os.path.join(WEB, "index.html"))
    v8_ids, v8_btns = page_parts(os.path.join(ROOT, "ramen-app", "index.html"))

    v9_src = io.open(os.path.join(WEB, "app.js"), encoding="utf-8").read()
    i18n_src = io.open(os.path.join(WEB, "i18n.js"), encoding="utf-8").read()
    v8_src = sync_catalog(io.open(os.path.join(ROOT, "tmp2", "v8.script.js"), encoding="utf-8").read(), v9_src)

    v8 = run(v8_src, v8_ids, v8_btns, "v8")
    v9 = run(v9_src, ids, btns, "ramen-web")

    extra = run_web_extra(v9_src, ids, btns, "v11 extra", i18n_src)

    if dump:
        print(json.dumps({"v8": v8, "v9": v9, "extra": extra}, ensure_ascii=False, indent=2))

    print("[v11 extra] steps:", ", ".join(extra.get("steps") or []) or "(none)")
    if extra.get("error"):
        print("  ERROR:", extra["error"])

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
    checks = 0
    for tag in sorted(v8["hashes"]):
        for key in sorted(v8["hashes"][tag]):
            if key in SKIP_HASH_KEYS or (tag, key) in SKIP_TAG_HASH:
                continue
            checks += 1
            a = v8["hashes"][tag][key]
            b = v9["hashes"].get(tag, {}).get(key)
            if a != b:
                fails += 1
                print("DIFF %s.%s v8=%s v9=%s" % (tag, key, a, b))
        for key in sorted(v8["counts"][tag]):
            checks += 1
            a = v8["counts"][tag][key]
            b = v9["counts"].get(tag, {}).get(key)
            if a != b:
                fails += 1
                print("DIFF %s.%s v8=%r v9=%r" % (tag, key, a, b))
    for key in sorted(v8["local"]):
        checks += 1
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
    extra_fails = [s for s in (extra.get("steps") or []) if not s.endswith(":ok")]
    if extra.get("error") or extra_fails:
        fails += 1 + len(extra_fails)
        print("v11 extra failed steps:", extra_fails or extra.get("error"))
    bad_steps = [s for s in v9["steps"] if s.endswith(":ok") is False]
    if bad_steps:
        print("v9 failed steps:", bad_steps)
        fails += len(bad_steps)
    if any(s.endswith(":FAIL") or ":FAIL " in s for s in v8["steps"]):
        fails += 1
        print("v8 failed steps:", v8["steps"])
    print()
    print("RESULT:", "PASS (v8 == v9, %d checks)" % checks if fails == 0 else "FAIL (%d diffs)" % fails)
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
