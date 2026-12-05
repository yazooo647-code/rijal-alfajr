import asyncio
from playwright.async_api import async_playwright
UA='Mozilla/5.0 (Linux; Android 13; SM-A536B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Mobile Safari/537.36'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        # الرابط على أندرويد ببيانات حقيقية
        c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,user_agent=UA,permissions=['clipboard-read','clipboard-write'])
        pg=await c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('http://localhost:8765/app.html'); await pg.wait_for_timeout(900)
        await pg.evaluate("closeModal(); clearDemo(); S.demo=false; for(let i=1;i<=25;i++) S.kids.push({id:'k'+i,name:'ولد '+i,phone:'',joined:todayKey(),no:i,group:''}); S.att[todayKey()]=['k1','k2']; S.mosque='مسجد التجربة'; save(); render()")
        await pg.wait_for_timeout(300); await pg.screenshot(path='w1.png')
        await pg.click('[data-act=to-app]'); await pg.wait_for_timeout(300); await pg.click('#ta-pack'); await pg.wait_for_timeout(500)
        await pg.screenshot(path='w2.png')
        code=await pg.evaluate("navigator.clipboard.readText()"); print('code len',len(code))
        # التطبيق: تخزين فاضي
        c2=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,user_agent=UA,permissions=['clipboard-read','clipboard-write'])
        await c2.add_init_script("sessionStorage.setItem('rf.twa','1')")
        pg2=await c2.new_page(); pg2.on('pageerror',lambda e:errs.append(str(e)))
        await pg2.goto('http://localhost:8765/app.html'); await pg2.wait_for_timeout(1200)
        await pg2.screenshot(path='w3.png')
        await pg2.evaluate(f"navigator.clipboard.writeText({code!r})")
        await pg2.click('#tw-paste'); await pg2.wait_for_timeout(600)
        await pg2.click('.modal button.btn-gold, #cb-ok', timeout=3000) if await pg2.query_selector('#cb-ok') else None
        btns=await pg2.evaluate("Array.from(document.querySelectorAll('.modal button')).map(b=>b.textContent)"); print('confirm buttons',btns)
        await pg2.evaluate("(Array.from(document.querySelectorAll('.modal button')).find(b=>/استيراد|متابعة|نعم/.test(b.textContent))||{}).click&&Array.from(document.querySelectorAll('.modal button')).find(b=>/استيراد|متابعة|نعم/.test(b.textContent)).click()")
        await pg2.wait_for_timeout(600)
        print(await pg2.evaluate("JSON.stringify([S.mosque,S.kids.length,S.demo,Object.keys(S.att[todayKey()]||{}).length, !!document.querySelector('[data-act=to-app]')])"))
        await pg2.screenshot(path='w4.png')
        print('errors',errs); await b.close()
asyncio.run(main())
