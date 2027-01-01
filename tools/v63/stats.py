# -*- coding: utf-8 -*-
"""v63 통계 — 도감 종수·국가·분류·형태·제조사·맵기·PER100 평균·국가별 100g당 평균(distP100List) 확인."""
import io, json, os, sys
import quickjs

HERE = os.path.dirname(os.path.abspath(__file__)); WEB = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(WEB, 'tests'))
import quickjs_parity as Q  # noqa: E402

ids, btns = Q.page_parts(os.path.join(WEB, 'index.html'))
src = io.open(os.path.join(WEB, 'app.js'), encoding='utf-8').read()
i18n = io.open(os.path.join(WEB, 'i18n.js'), encoding='utf-8').read()
probe = r'''
globalThis.__STATS__ = (function(){
  const nations = {}; RAMEN.forEach(r=>{ const c = r.country || NATION_IDS[r.id] || "KR"; nations[c]=(nations[c]||0)+1; });
  const cats={}, fmts={}, heat={};
  RAMEN.forEach(r=>{ cats[r.cat]=(cats[r.cat]||0)+1; r.formats.forEach(f=>fmts[f]=(fmts[f]||0)+1); heat[r.taste.heat]=(heat[r.taste.heat]||0)+1; });
  const fresh=RAMEN.filter(r=>String(r.releasedAt||"").slice(0,4)==="2026").length;
  const lowNa=RAMEN.filter(r=>{ const v=NUTRI[r.id]; return v && v.na!==null && v.na<=1500; }).length;
  const imp=RAMEN.filter(r=> (r.country || NATION_IDS[r.id] || "KR")!=="KR").length;
  const microCnt=RAMEN.filter(r=>!!MICRO[r.id]).length;
  const light=RAMEN.filter(r=>{ const v=NUTRI[r.id]; return v && v.kcal!==null && v.kcal<=400; }).length;
  const brands={}; RAMEN.forEach(r=>{ brands[r.brand.ko]=1; });
  const newIds=["nongshim-shin-ramyun-haemul-eomuk", "gs25-ghwahchun-aju-maeun-jjamppong", "gs25-hong-ramyeon-maeun-cheese-bokkeum", "gs25-ghwahchun-jjajang-gopbaei-cup", "seven-premium-okura-mekabu-katsuokombu-udon", "lawson-yoshimuraya-tonkotsu-shoyu", "lawson-wakamusha-tokunou-umakara-tori-taiwan", "lawson-sapporo-ebisoba-ichigen-ebimiso", "famima-niboshimania-kake-niboshi-soba", "tw-ttl-huadiao-chicken-noodle-bowl", "tw-unipresident-shiaoguang-spicy-mushroom-bag", "tw-unipresident-rouzao-flavor-bag", "mama-thai-connext-pad-thai-90g", "nissin-us-cup-noodles-stir-fry-sweet-chili"];;
  return JSON.stringify({total:RAMEN.length,nations,cats,fmts,heat,brands:Object.keys(brands).length,fresh,lowNa,imp,micro:microCnt,nutri:Object.keys(NUTRI).length,light,
    per100:PER100_AVG, per100n:Object.keys(PER100).length, dist:distP100List(),
    newPer100:newIds.map(id=>[id, PER100[id]||null])});
})();
'''
i = src.rindex("})();")
src2 = src[:i] + probe + "\n})();"
ctx = quickjs.Context(); ctx.set_memory_limit(2048 * 1024 * 1024)
ctx.eval("globalThis.__IDS__ = %s; globalThis.__BTNS__ = %s;" % (json.dumps(json.dumps(ids, ensure_ascii=False)), json.dumps(json.dumps(btns, ensure_ascii=False))))
ctx.eval(Q.SHIM)
ctx.eval(i18n)
ctx.eval(src2)
out = json.loads(ctx.get('__STATS__'))
print(json.dumps(out, ensure_ascii=False, indent=1))
