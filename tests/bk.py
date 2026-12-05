import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,accept_downloads=True)
        await c.route('**/announce.json*', lambda r: r.fulfill(status=404, body=''))
        pg=await c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('http://localhost:8765/app.html'); await pg.wait_for_timeout(800)
        await pg.evaluate("closeModal(); clearDemo(); S.imam='x'; S.imamAsked=true; S.mosque='مسجد الخير'; for(let i=1;i<=40;i++) S.kids.push({id:'k'+i,name:'ولد '+i,phone:'',joined:todayKey(),no:i,group:''}); save()")
        await pg.reload(); await pg.wait_for_timeout(6800)
        print('banner:', await pg.evaluate("!!document.querySelector('.alert-banner [data-act=bk-share]')"), 'modal:', await pg.evaluate("!!document.querySelector('.modal [data-act=bk-share]')"))
        await pg.screenshot(path='/home/claude/bk-preview.png')
        async with pg.expect_download() as dl:
            await pg.click('.modal [data-act=bk-share]')
        d=await dl.value; path='/tmp/imptest/bk.json'; await d.save_as(path)
        print('file:', d.suggested_filename, 'kids in file:', len(json.load(open(path))['kids']))
        await pg.wait_for_timeout(400)
        print('banner after:', await pg.evaluate("!!document.querySelector('.alert-banner [data-act=bk-share]')"))
        # استرجاع: امسح كل شي واستورد الملف
        await pg.evaluate("S.kids=S.kids.slice(0,5); save(); render(); openSettings()"); await pg.wait_for_timeout(300)
        await pg.set_input_files('#st-file', path); await pg.wait_for_timeout(500)
        print('confirm:', await pg.evaluate("Array.from(document.querySelectorAll('.modal button')).map(b=>b.textContent.trim())"))
        await pg.evaluate("(Array.from(document.querySelectorAll('.modal button')).find(b=>/استيراد|نعم|استبدال/.test(b.textContent))||{click(){}}).click()")
        await pg.wait_for_timeout(500)
        print('restored kids:', await pg.evaluate("S.kids.length"), 'errors', errs)
        await b.close()
asyncio.run(main())
