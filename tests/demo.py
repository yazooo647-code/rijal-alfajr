import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=await b.new_context(viewport={'width':390,'height':844})
        await c.route('**/announce.json*', lambda r: r.fulfill(status=404, body=''))
        pg=await c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        # حالة مستخدم قديم عالق: تجريبي + أولاد حقيقيين محفوظين بالإصدار القديم
        await pg.goto('http://localhost:8765/app.html'); await pg.wait_for_timeout(800)
        await pg.evaluate("closeModal(); for(let i=0;i<30;i++) S.kids.push({id:'r'+i,name:'حقيقي '+i,phone:'',joined:todayKey(),no:100+i,group:''}); localStorage.setItem(LS_KEY, JSON.stringify(S))")
        print('before reload demo:', await pg.evaluate("[S.demo, S.kids.length]"))
        await pg.reload(); await pg.wait_for_timeout(1000)
        print('after reload:', await pg.evaluate("[S.demo, S.kids.length, S.kids.filter(k=>k.demo).length, hasReal()]"))
        # مستخدم جديد يضيف ولد بالنموذج
        c2=await b.new_context(viewport={'width':390,'height':844}); await c2.route('**/announce.json*', lambda r: r.fulfill(status=404, body=''))
        p2=await c2.new_page(); p2.on('pageerror',lambda e:errs.append(str(e)))
        await p2.goto('http://localhost:8765/app.html'); await p2.wait_for_timeout(900)
        await p2.evaluate("closeModal(); kidForm()")
        await p2.wait_for_timeout(300)
        await p2.fill('#kid-name','محمد الخطيب'); 
        await p2.evaluate("document.querySelector('#kid-form, form') && 0"); 
        btn=await p2.evaluate_handle("Array.from(document.querySelectorAll('.modal button')).find(b=>/حفظ|إضافة|أضف/.test(b.textContent))")
        await btn.click(); await p2.wait_for_timeout(500)
        await p2.reload(); await p2.wait_for_timeout(900)
        print('new user after add+reload:', await p2.evaluate("[S.demo, S.kids.map(k=>k.name)]"))
        print('errors', errs); await b.close()
asyncio.run(main())
