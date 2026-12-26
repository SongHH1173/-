# -*- coding: utf-8 -*-
import io, json, os, re, sys
import quickjs
HERE=os.path.dirname(os.path.abspath(__file__)); WEB=os.path.dirname(os.path.dirname(HERE))
src=io.open(os.path.join(WEB,'app.js'),encoding='utf-8').read()
def block(start, endmark='\n};'):
    i=src.index(start); j=src.index(endmark, i)+len(endmark); return src[i:j]
def iife_block(start):
    i=src.index(start); j=src.index('})();', i)+5; return src[i:j]
parts=[src[:src.index('(function(){')]]
parts.append(block('const NATION_IDS = {'))
for st in ['const NUTRI = (() => {','const MICRO = (() => {','const PER100 = (() => {','const PER100_AVG = (() => {']:
    parts.append(iife_block(st))
code='\n'.join(parts)+r'''
(function(){
  const nations = {}; RAMEN.forEach(r=>{ const c = r.country || NATION_IDS[r.id] || "KR"; nations[c]=(nations[c]||0)+1; });
  const cats={}, fmts={}, heat={};
  RAMEN.forEach(r=>{ cats[r.cat]=(cats[r.cat]||0)+1; r.formats.forEach(f=>fmts[f]=(fmts[f]||0)+1); heat[r.taste.heat]=(heat[r.taste.heat]||0)+1; });
  const fresh=RAMEN.filter(r=>String(r.releasedAt||"").slice(0,4)==="2026").length;
  const lowNa=RAMEN.filter(r=>{ const v=NUTRI[r.id]; return v && v.na!==null && v.na<=1500; }).length;
  const imp=RAMEN.filter(r=> (r.country || NATION_IDS[r.id] || "KR")!=="KR").length;
  const microCnt=RAMEN.filter(r=>!!MICRO[r.id]).length;
  const light=RAMEN.filter(r=>{ const v=NUTRI[r.id]; return v && v.kcal!==null && v.kcal<=400; }).length;
  const priceLow=RAMEN.filter(r=>{ const c=(r.country||NATION_IDS[r.id]||"KR"); if(c!=="KR") return false; return r.formats.some(f=>r.price[f] && r.price[f]<=1000); }).length;
  const names={}; RAMEN.forEach(r=>{ const b=r.brand.ko; if(!(b in names)) names[b]=1; });
  return JSON.stringify({total:RAMEN.length,nations,cats,fmts,heat,brands:Object.keys(names).length,fresh,lowNa,imp,micro:microCnt,nutri:Object.keys(NUTRI).length,light,priceLow,per100:PER100_AVG,per100n:Object.keys(PER100).length});
})()
'''
ctx=quickjs.Context(); ctx.set_memory_limit(2048*1024*1024)
out=json.loads(ctx.eval(code))
print(json.dumps(out,ensure_ascii=False,indent=1))
