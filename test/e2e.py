#!/usr/bin/env python3
"""Headless-Chrome end-to-end checks over the Chrome DevTools Protocol. No npm packages.
   python3 -m pip install websocket-client   (only dependency)
   python3 test/e2e.py        -> exit 1 on any failure"""
import json, subprocess, time, urllib.request, pathlib, sys, tempfile
import websocket

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHROME = next((c for c in ("google-chrome", "chromium", "chromium-browser") if subprocess.call(["which", c], stdout=subprocess.DEVNULL) == 0), None)
PORT = 9333
proc = subprocess.Popen([CHROME, "--headless=new", "--no-sandbox", "--disable-gpu", f"--remote-debugging-port={PORT}",
                         f"--user-data-dir={tempfile.mkdtemp()}", "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
for _ in range(50):
    try: tabs = json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json")); break
    except Exception: time.sleep(.2)
ws = websocket.create_connection([t for t in tabs if t["type"] == "page"][0]["webSocketDebuggerUrl"], timeout=30)
_id = 0
def cmd(method, **params):
    global _id; _id += 1; ws.send(json.dumps({"id": _id, "method": method, "params": params}))
    while True:
        m = json.loads(ws.recv())
        if m.get("id") == _id: return m.get("result", {})
def ev(js):
    r = cmd("Runtime.evaluate", expression=js, awaitPromise=True, returnByValue=True)
    if "exceptionDetails" in r: raise RuntimeError(r["exceptionDetails"].get("exception", {}).get("description", "js error"))
    return r["result"].get("value")
def go(path, width=390):
    cmd("Emulation.setDeviceMetricsOverride", width=width, height=800, deviceScaleFactor=1, mobile=width < 500)
    cmd("Page.navigate", url=f"file://{ROOT}/{path}"); time.sleep(1.2)
def sleep(s): time.sleep(s)

fails = []
def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail and not ok else "")); 
    if not ok: fails.append(name)

# 1. parent gate
go("examples/screens/gate-open.html")
check("gate renders as a modal dialog", ev("!!document.querySelector('.ux4g-kids-scrim [role=dialog][aria-modal=true]')"))
check("gate makes the page behind it inert", ev("document.querySelector('h1').closest('body > *').inert === true || document.body.querySelector('h1').parentElement.inert === true || [...document.body.children].some(n=>n.inert)"))
ev("window.__q = document.getElementById('kids-gate-q').textContent")
def solve(): return ev("(()=>{const m=document.getElementById('kids-gate-q').textContent.match(/(\\d+)\\s*\\u00d7\\s*(\\d+)/);return String(m[1]*m[2])})()")
ans = solve()
for i in range(3):
    ev("(()=>{const i=document.getElementById('kids-gate-a');i.value='1';document.querySelector('[data-x=ok]').click()})()")
check("three wrong answers lock the gate", "Locked" in ev("document.getElementById('kids-gate-m').textContent"))
ev(f"(()=>{{const i=document.getElementById('kids-gate-a');i.value='{ans}';document.querySelector('[data-x=ok]').click()}})()")
check("correct answer is refused while locked", ev("!!document.querySelector('.ux4g-kids-scrim')") and "wait" in ev("document.getElementById('kids-gate-m').textContent").lower())
ev("document.querySelector('[data-x=cancel]').click()")
check("go back closes gate and un-inerts page", ev("!document.querySelector('.ux4g-kids-scrim') && ![...document.body.children].some(n=>n.inert)"))
ev("window.__passed = false; ux4gKids.gate({onPass(){window.__passed = true}})")
ans = solve()
ev(f"(()=>{{document.getElementById('kids-gate-a').value='{ans}';document.querySelector('[data-x=ok]').click()}})()")
check("correct answer passes and fires onPass", ev("window.__passed === true && !document.querySelector('.ux4g-kids-scrim')"))
ev("ux4gKids.gate({}); document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape'}))")
ev("document.querySelector('.ux4g-kids-scrim') && document.querySelector('.ux4g-kids-scrim').dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true}))")
check("Escape closes the gate", ev("!document.querySelector('.ux4g-kids-scrim')"))

# 2. toast is text only
go("examples/screens/rewards.html")
ev("ux4gKids.toast('<img src=x id=pwn onerror=\"window.__xss=1\">')"); sleep(.3)
check("toast renders HTML as text (no injection)", ev("!document.getElementById('pwn') && !window.__xss && document.querySelector('.ux4g-kids-toast span:nth-child(2)').textContent.startsWith('<img')"))
check("toast region is a polite live region", ev("document.querySelector('.ux4g-kids-toasts').getAttribute('aria-live')==='polite'"))
ev("document.getElementById('earn').click()"); sleep(.2)
check("earning a star updates the accessible label", ev("document.getElementById('big').getAttribute('aria-label')==='4 of 5 stars'"))

# 3. hold to confirm
go("examples/screens/parent-gate.html")
ev("window.__held=0; const b=document.querySelector('[data-kids-hold]'); b.addEventListener('kids:hold',()=>window.__held++); b.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))")
sleep(.5); ev("document.querySelector('[data-kids-hold]').dispatchEvent(new PointerEvent('pointerup',{bubbles:true}))"); sleep(1.0)
check("early release does not fire hold", ev("window.__held===0"))
ev("document.querySelector('[data-kids-hold]').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))"); sleep(1.6)
check("full hold fires kids:hold once", ev("window.__held===1"))

# 4. layout: no horizontal scroll at 320px, touch targets, names
screens = ["home", "story", "rewards", "parent-gate", "consent", "settings", "gate-open"]
for s in screens:
    go(f"examples/screens/{s}.html", width=320)
    ov = ev("document.documentElement.scrollWidth - document.documentElement.clientWidth")
    check(f"{s}: no horizontal scroll at 320px", ov <= 0, f"overflow {ov}px")
    small = ev("""[...document.querySelectorAll('a[class*=ux4g-kids-],button,input:not([type=hidden]),select')].filter(e=>{
        const r=e.getBoundingClientRect(); if(!r.width) return false;
        if(e.matches('input[type=checkbox]')) { const l=e.closest('label,li'); const lr=l?l.getBoundingClientRect():r; return Math.min(lr.width,lr.height)<48 }
        if(e.closest('.ux4g-kids-toggle')&&e.matches('input')) return false;
        return Math.min(r.width,r.height)<48 }).map(e=>e.className+':'+e.textContent.trim().slice(0,12))""")
    check(f"{s}: every control is at least 48px", not small, ", ".join(small))
    unnamed = ev("""[...document.querySelectorAll('button,a[href],input,select')].filter(e=>{
        const t=(e.getAttribute('aria-label')||e.textContent||'').trim(); const lab=e.labels&&e.labels.length; return !t&&!lab&&!e.getAttribute('aria-labelledby') }).length""")
    check(f"{s}: every control has an accessible name", unnamed == 0, f"{unnamed} unnamed")
    check(f"{s}: html has lang and a title", ev("!!document.documentElement.lang && !!document.title"))

# 4b. computed contrast of stock UX4G components under the clay theme
go("examples/stock-frame.html?theme=clay")
rows = json.loads(ev("""(()=>{const out=[];for(const k of ['info','success','warning','error']){const e=document.createElement('div');e.className='ux4g-alert ux4g-alert-'+k;e.innerHTML='<span>x</span>';document.body.appendChild(e);const c=getComputedStyle(e);out.push(['alert-'+k,c.color,c.backgroundColor])}
for(const k of ['danger','primary']){const e=document.createElement('button');e.className='ux4g-btn-'+k+' ux4g-btn-m';e.textContent='x';document.body.appendChild(e);const c=getComputedStyle(e);out.push(['btn-'+k,c.color,c.backgroundColor])}return JSON.stringify(out)})()"""))
import re
def _lum(c):
    c = [x / 255 for x in c]; c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]; return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
for name, fg, bg in rows:
    a, b = _lum([float(x) for x in re.findall(r"[\d.]+", fg)[:3]]), _lum([float(x) for x in re.findall(r"[\d.]+", bg)[:3]])
    r = (max(a, b) + .05) / (min(a, b) + .05)
    check(f"clay: {name} text contrast >= 4.5:1", r >= 4.5, f"{r:.2f}")

# 5. reduced motion
cmd("Emulation.setEmulatedMedia", features=[{"name": "prefers-reduced-motion", "value": "reduce"}])
go("examples/screens/rewards.html")
dur = ev("getComputedStyle(document.querySelector('.ux4g-kids-bar > span')).transitionDuration")
check("reduced motion disables transitions", dur in ("0s", "0.01ms", "1e-05s"), dur)

print(f"\n{'ALL PASSED' if not fails else str(len(fails)) + ' FAILED'}")
proc.terminate(); sys.exit(1 if fails else 0)
