import asyncio, json
from playwright.async_api import async_playwright
hits=[
 {'path':'mosque/ريف دمشق/مسجد الخير','title':'مسجد الخير — ريف دمشق — أولاد: +٥٠','count':1,'event':True,'stats':[{'day':'2026-11-20','daily':1}]},
 {'path':'msnap/ريف دمشق/مسجد الخير/2026-12-04/156/120/0','title':'','count':1,'event':True,'stats':[]},
 {'path':'mreg/abc234/عين ترما/جامع طلحة والزبير','title':'','count':1,'event':True,'stats':[]},
 {'path':'asnap/abc234/2026-12-05/305/211/0','title':'','count':2,'event':True,'stats':[]},
 {'path':'asnap/zzq789/2026-12-05/40/31/0','title':'','count':1,'event':True,'stats':[]},
 {'path':'asnap/kkp222/2026-12-03/12/9/0','title':'','count':1,'event':True,'stats':[]},
 {'path':'snap/2026-12-05/305/211','title':'','count':2,'event':True,'stats':[]},
 {'path':'snap/2026-12-05/40/31','title':'','count':1,'event':True,'stats':[]},
 {'path':'snap/2026-12-05/22/18','title':'','count':1,'event':True,'stats':[]},{'path':'snap/2026-12-04/64/50','title':'','count':1,'event':True,'stats':[]},{'path':'snap/2026-12-03/64/41','title':'','count':1,'event':True,'stats':[]},
 {'path':'event/new-device','title':'','count':9,'event':True,'stats':[]},
]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await (await b.new_context(viewport={'width':1100,'height':1400})).new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.route('**/api.github.com/**', lambda r: r.fulfill(status=404, body=''))
        await pg.route('**/raw.githubusercontent.com/**', lambda r: r.fulfill(status=404, body=''))
        await pg.goto('http://localhost:8765/admin.html'); await pg.wait_for_timeout(600)
        H=json.dumps(hits)
        await pg.evaluate(f"ls.set(TK,'x'); decoded={{periods:{{7:{H},365:{H}}},generatedAt:new Date().toISOString()}}; data={{hits:{H},generatedAt:decoded.generatedAt}}; refresh=async()=>{{}}; render()")
        await pg.wait_for_timeout(500)
        el=await pg.query_selector("text=كل المساجد يلي عم تستخدم التطبيق")
        if el:
            await pg.screenshot(path='/home/claude/adm-top.png', clip={'x':0,'y':0,'width':1100,'height':700})
        print('errors', errs, 'found', bool(el))
        await b.close()
asyncio.run(main())
