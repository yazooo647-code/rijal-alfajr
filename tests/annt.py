import asyncio, json
from playwright.async_api import async_playwright
UA='Mozilla/5.0 (Linux; Android 13; SM-A536B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Mobile Safari/537.36'
A=open('/tmp/imptest/ann.json').read()
async def run(b, ua, twa=False, tag=''):
    c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,user_agent=ua)
    if twa: await c.add_init_script("sessionStorage.setItem('rf.twa','1')")
    await c.route('**/announce.json*', lambda r: r.fulfill(status=200, body=A, content_type='application/json'))
    pg=await c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/app.html'); await pg.wait_for_timeout(800)
    await pg.evaluate("closeModal(); clearDemo(); S.demo=false; S.imam='x'; for(let i=1;i<=5;i++) S.kids.push({id:'k'+i,name:'ولد '+i,phone:'',joined:todayKey(),no:i,group:''}); save(); render(); localStorage.removeItem('rijalAlFajr.ann'); checkAnnounce()")
    await pg.wait_for_timeout(1500)
    shown=await pg.evaluate("!!document.querySelector('#ann-toapp')")
    if shown and tag=='android':
        await pg.screenshot(path='/home/claude/ann-preview.png')
        await pg.click('#ann-toapp'); await pg.wait_for_timeout(600)
        shown=(shown, await pg.evaluate("!!document.querySelector('#ta-pack')"))
    print(tag, shown, errs); await c.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        await run(b, UA, tag='android')
        await run(b, UA, twa=True, tag='twa')
        await run(b, 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 Version/17.0 Mobile/15E148 Safari/604.1', tag='iphone')
        await b.close()
asyncio.run(main())
