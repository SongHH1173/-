# -*- coding: utf-8 -*-
"""QuickJS로 tests/cases_web.js 를 분할 실행한다.
  python3 tools/v52/run_cases.py            # 전체
  python3 tools/v52/run_cases.py A B        # 인덱스 [A,B) 스텝만 실행
"""
import io, json, os, re, sys, time
import quickjs
HERE=os.path.dirname(os.path.abspath(__file__)); WEB=os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(WEB,'tests'))
import quickjs_parity as Q

T0=time.time()
cases=io.open(os.path.join(WEB,'tests','cases_web.js'),encoding='utf-8').read()
names=re.findall(r'\n  step\("([^"]+)"', cases)
print('steps',len(names),names)
sel=names
SAVE=LOAD=None
args=[a for a in sys.argv[1:] if not a.startswith('--')]
for a in sys.argv[1:]:
    if a.startswith('--save='): SAVE=a.split('=',1)[1]
    if a.startswith('--load='): LOAD=a.split('=',1)[1]
ONLY=None
for a in sys.argv[1:]:
    if a.startswith('--only='): ONLY=a.split('=',1)[1].split(',')
if ONLY:
    sel=ONLY
elif len(args)>=2:
    a,b=int(args[0]),int(args[1]); sel=names[a:b]
# patch step() to skip non-selected
patched=cases.replace(
  '  function step(name, fn) {\n    try { fn(); R.steps.push(name + ":ok"); }',
  '  var __SEL__ = %s;\n  function step(name, fn) {\n    if (__SEL__.indexOf(name) < 0) { R.steps.push(name + ":skip"); return; }\n    console.log("start " + name);\n    try { fn(); R.steps.push(name + ":ok"); }' % json.dumps(sel))
print('patched?', 'start ' in patched, flush=True)
ids,btns=Q.page_parts(os.path.join(WEB,'index.html'))
src=io.open(os.path.join(WEB,'app.js'),encoding='utf-8').read()
i18n=io.open(os.path.join(WEB,'i18n.js'),encoding='utf-8').read()
ctx=quickjs.Context(); ctx.set_memory_limit(2048*1024*1024)
ctx.add_callable('__log', lambda x: print('[LOG %.1f]' % (time.time()-T0), x, flush=True))
ctx.eval("globalThis.__IDS__ = %s; globalThis.__BTNS__ = %s;" % (json.dumps(json.dumps(ids,ensure_ascii=False)), json.dumps(json.dumps(btns,ensure_ascii=False))))
ctx.eval(Q.SHIM); ctx.eval('console.log = function(s){ __log(String(s)); };')
if LOAD:
    st=json.load(open(LOAD,encoding='utf-8'))
    for k,v in st.items(): ctx.eval('localStorage.setItem(%s, %s);' % (json.dumps(k), json.dumps(v)))
ctx.eval(i18n); ctx.eval(src)
t=time.time()
try:
    ctx.eval(patched)
except Exception as e:
    print('CASES ERROR', e)
out=json.loads(ctx.get('__RESULT2'))
if SAVE:
    st=json.loads(ctx.eval('(function(){var o={}; for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i); o[k]=localStorage.getItem(k);} return JSON.stringify(o);})()'))
    json.dump(st, open(SAVE,'w',encoding='utf-8'), ensure_ascii=False)
    print('saved state', SAVE, list(st.keys()))
print('time', round(time.time()-t,1))
bad=[s for s in out['steps'] if s.endswith(':ok') or s.endswith(':skip') is False]
ok=[s for s in out['steps'] if s.endswith(':ok')]
fail=[s for s in out['steps'] if ':FAIL' in s]
print('ok',len(ok),'fail',len(fail),'skip',len([s for s in out['steps'] if s.endswith(':skip')]))
for s in fail: print(' FAIL',s)
sys.exit(1 if fail else 0)
