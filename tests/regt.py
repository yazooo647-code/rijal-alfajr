import asyncio
from playwright.async_api import async_playwright
A=open('/tmp/imptest/reg.json').read()
async def run(b, registered):
    c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2)
    await c.route('**/announce.json*', lambda r: r.fulfill(status=200, body=A, content_type='application/json'))
    pg=await c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/app.html'); await pg.wait_for_timeout(800)
    reg = "S.registered={mosque:'مسجد',city:'دمشق',date:todayKey()};" if registered else ""
    await pg.evaluate("closeModal(); clearDemo(); S.imam='x'; S.imamAsked=true; "+reg+" for(let i=1;i<=5;i++) S.kids.push({id:'k'+i,name:'ولد '+i,phone:'',joined:todayKey(),no:i,group:''}); save(); render(); localStorage.removeItem('rijalAlFajr.ann'); checkAnnounce()")
    await pg.wait_for_timeout(1500)
    shown=await pg.evaluate("!!document.querySelector('#modal-root [data-act=register]')")
    if shown and not registered: await pg.screenshot(path='/home/claude/reg-preview.png')
    again=None
    if shown:
        await pg.evaluate("closeModal()"); await pg.evaluate("UI.annOpen=null; checkAnnounce()"); await pg.wait_for_timeout(1200)
        again=await pg.evaluate("!!document.querySelector('#modal-root [data-act=register]')")
        # يوم جديد
        await pg.evaluate("closeModal(); const s=lsGet('rijalAlFajr.ann',[]); lsSet('rijalAlFajr.ann', s.map(x=>x.replace(/@.*/,'@2000-01-01'))); checkAnnounce()"); await pg.wait_for_timeout(1200)
        again=(again, await pg.evaluate("!!document.querySelector('#modal-root [data-act=register]')"))
    print('registered' if registered else 'unregistered', 'shown:', shown, 'same day again / next day:', again, errs); await c.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        await run(b, False); await run(b, True); await b.close()
asyncio.run(main())
