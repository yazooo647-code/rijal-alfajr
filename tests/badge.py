import asyncio, base64
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=await b.new_context(viewport={'width':390,'height':844})
        await c.route('**/announce.json*', lambda r: r.fulfill(status=404, body=''))
        pg=await c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('http://localhost:8765/app.html'); await pg.wait_for_timeout(1200)
        names=['ابراهيم الكردي','عبد الرحمن زياد خليل','محمد عبد القادر عبد الهادي','زيد','فاتح مازن بايزيد','محمد كريم البوابيجي','عمر','يوسف الافتريسي','مصطفى مؤمن الحمراوي','حمزة الجبان','نور الدين البدوي','جود المنعم']
        js="closeModal(); clearDemo(); S.mosque='جامع طلحة والزبير'; S.imam='x'; S.imamAsked=true; ensureQrKey(); S.groups=[{id:'g1',name:'الأشبال'}];"+"".join(f"S.kids.push({{id:'k{i}',name:'{n}',phone:'',joined:todayKey(),no:{i+1 if i<9 else 100+i},group:'{'g1' if i%3==0 else ''}'}});" for i,n in enumerate(names))+"save();"
        await pg.evaluate(js)
        b64=await pg.evaluate("(async()=>{const bl=await badgesPDF(S.kids.slice()); const buf=new Uint8Array(await bl.arrayBuffer()); let s=''; for(const x of buf) s+=String.fromCharCode(x); return btoa(s);})()")
        open('/tmp/imptest/cards.pdf','wb').write(base64.b64decode(b64))
        print('errors',errs); await b.close()
asyncio.run(main())
