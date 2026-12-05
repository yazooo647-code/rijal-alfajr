import asyncio, base64
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,user_agent='Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 Chrome/120 Mobile Safari/537.36')
        await c.route('**/announce.json*', lambda r: r.fulfill(status=404, body=''))
        pg=await c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('http://localhost:8765/app.html'); await pg.wait_for_timeout(1000)
        names=['عبد الرحمن زياد خليل','محمد كريم البوابيجي','حمزة الجبان','يوسف الافتريسي','عمر','زيد البقاعي','مصطفى مؤمن الحمراوي','ليث بدر الدين','جعفر نور','أنس دياب']
        await pg.evaluate("""closeModal(); clearDemo(); S.mosque='جامع طلحة والزبير'; S.imam='x'; S.imamAsked=true; S.registered={mosque:'x',city:'y',date:todayKey()};
          const N=%s; for(let i=0;i<120;i++) S.kids.push({id:'k'+i,name:N[i%%N.length]+(i>=N.length?' '+(i+1):''),phone:'',joined:'2026-12-01',no:i+1,group:''});
          S.att[todayKey()]=S.kids.filter((k,i)=>i%%5).map(k=>k.id); lsSet(LS_KEY+'.lastBk',Date.now()); save(); UI.tab='att'; UI.viewDate=todayKey(); render()""" % names)
        await pg.wait_for_timeout(500); await pg.evaluate("window.scrollTo(0,0)")
        await pg.screenshot(path='/home/claude/rp-bar.png')
        await pg.click('[data-act=report]'); await pg.wait_for_timeout(400)
        await pg.screenshot(path='/home/claude/rp-modal.png')
        print(await pg.evaluate("reportText(reportData(), false).slice(0,300)"))
        b64=await pg.evaluate("(async()=>{const bl=await reportPDF(reportData()); const buf=new Uint8Array(await bl.arrayBuffer()); let s=''; for(const x of buf) s+=String.fromCharCode(x); return btoa(s);})()")
        open('/tmp/imptest/rep.pdf','wb').write(base64.b64decode(b64))
        print('errors', errs); await b.close()
asyncio.run(main())
