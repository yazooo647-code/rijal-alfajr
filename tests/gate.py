import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2)
        await c.route('**/announce.json*', lambda r: r.fulfill(status=404, body=''))
        pg=await c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('http://localhost:8765/app.html'); await pg.wait_for_timeout(5000)
        print('fresh demo user gate:', await pg.evaluate("!!document.querySelector('#rg-m')"))
        await pg.evaluate("closeModal(); clearDemo(); S.imam='x'; S.imamAsked=true; for(let i=1;i<=8;i++) S.kids.push({id:'k'+i,name:'ولد '+i,phone:'',joined:todayKey(),no:i,group:''}); lsSet(LS_KEY+'.lastBk',Date.now()); save()")
        await pg.reload(); await pg.wait_for_timeout(5000)
        print('real unregistered gate:', await pg.evaluate("!!document.querySelector('#rg-m')"), 'locked', await pg.evaluate("UI.locked"))
        await pg.screenshot(path='/home/claude/gate.png')
        await pg.evaluate("closeModal()"); print('still open after close:', await pg.evaluate("document.querySelector('#modal-root').classList.contains('open')"))
        await pg.fill('#rg-m','مسجد الرحمن'); await pg.fill('#rg-c','حمص'); await pg.click('#rg-ok'); await pg.wait_for_timeout(500)
        await pg.reload(); await pg.wait_for_timeout(5000)
        print('after register, gate again:', await pg.evaluate("!!document.querySelector('#rg-m')"), 'errors', errs)
        await b.close()
asyncio.run(main())
