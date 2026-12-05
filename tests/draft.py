import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2)
        await c.route('**/announce.json*', lambda r: r.fulfill(status=404, body=''))
        pg=await c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('http://localhost:8765/app.html'); await pg.wait_for_timeout(900)
        await pg.evaluate("closeModal(); clearDemo(); S.demo=false; S.imam='x'; S.imamAsked=true; for(let i=1;i<=35;i++) S.kids.push({id:'k'+i,name:'ولد '+i,phone:'',joined:todayKey(),no:i,group:''}); ensureQrKey&&ensureQrKey(); save(); UI.tab='att'; render()")
        await pg.wait_for_timeout(300)
        rows=await pg.query_selector_all('#view .kid-row')
        for r in rows[:28]: await r.click()
        # مسح وسامين
        await pg.evaluate("UI.draft=UI.draft; SCAN={recent:[],last:'',lastAt:0}; onScan('RF1:'+S.qrKey+':29'); onScan('RF1:'+S.qrKey+':30'); SCAN=null")
        print('btn:', await pg.evaluate("document.querySelector('#savebar').textContent.trim()"), 'draft:', await pg.evaluate("JSON.parse(localStorage.getItem(LS_KEY+'.draft')).ids.length"))
        await pg.reload(); await pg.wait_for_timeout(1500)
        await pg.screenshot(path='/home/claude/draft-restore.png')
        print('modal:', await pg.evaluate("!!document.querySelector('#dr-save')"))
        await pg.click('#dr-save'); await pg.wait_for_timeout(800)
        print('saved:', await pg.evaluate("(S.att[todayKey()]||[]).length"), 'draft left:', await pg.evaluate("localStorage.getItem(LS_KEY+'.draft')"))
        await pg.reload(); await pg.wait_for_timeout(1200)
        print('after reload modal:', await pg.evaluate("!!document.querySelector('#dr-save')"), 'errors', errs)
        await b.close()
asyncio.run(main())
