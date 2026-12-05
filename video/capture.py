import asyncio, json
from playwright.async_api import async_playwright
CSS=open('/home/claude/video/fonts/fonts.css').read()+"\n.demo-banner{display:none!important} #toast{display:none!important} .confetti{display:none!important}"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=3)
        pg=await ctx.new_page()
        await pg.goto('file:///home/claude/rijal-alfajr.html'); await pg.wait_for_timeout(600)
        await pg.evaluate("()=>{S.imam='الشيخ عبد الله';S.imamAsked=true;save();}")
        await pg.reload(); await pg.add_style_tag(content=CSS)
        await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(800)
        meta={}
        async def shot(name, full=False):
            await pg.wait_for_timeout(350)
            await pg.screenshot(path=f'shots/{name}.jpg',type='jpeg',quality=93,full_page=full)
        await shot('att0')
        rows=pg.locator('.kid-row'); n=await rows.count(); taps=[]
        order=[]
        for i in range(n):
            t=await rows.nth(i).inner_text()
            if any(x in t for x in ['حمزة','أحمد','عمر']): order.append(i)
        for k,i in enumerate(order):
            bb=await rows.nth(i).locator('.check').bounding_box()
            taps.append([bb['x']+bb['width']/2, bb['y']+bb['height']/2])
            await rows.nth(i).click(); await shot(f'att{k+1}')
        meta['taps']=taps
        sb=await pg.locator('[data-act=save-att]').bounding_box(); meta['save']=[sb['x']+sb['width']/2,sb['y']+sb['height']/2]
        await pg.click('[data-act=save-att]'); await pg.wait_for_timeout(1300); await shot('celebrate')
        await pg.click('#modal-root [data-act=open-cert]'); await pg.wait_for_timeout(900)
        await pg.evaluate("fitCert()"); await shot('certscreen')
        # الشهادة بحجمها الكامل
        await pg.evaluate("""()=>{const k=S.kids.find(x=>x.name.includes('حمزة'));const d=document.createElement('div');d.id='solo';d.style.cssText='position:fixed;left:0;top:0;z-index:9999';d.innerHTML=certHTML(k,'z');document.body.appendChild(d);}""")
        await pg.set_viewport_size({'width':800,'height':1130}); await pg.wait_for_timeout(500)
        await pg.locator('#solo .cert').screenshot(path='shots/cert.jpg',type='jpeg',quality=94)
        await pg.evaluate("document.getElementById('solo').remove()")
        await pg.set_viewport_size({'width':390,'height':844})
        await pg.click('[data-tab=kids]'); await shot('kids')
        await pg.locator('.kcard',has_text='حمزة').click(); await pg.wait_for_timeout(900); await pg.add_style_tag(content='.tabs{display:none!important}'); await shot('kid',True); await pg.add_style_tag(content='.tabs{display:grid!important}')
        h=await pg.evaluate("document.documentElement.scrollHeight"); meta['kidH']=h
        await pg.click('.tabs [data-act=settings]'); await shot('settings')
        json.dump(meta,open('shots/meta.json','w'))
        print(meta); await b.close()
asyncio.run(main())
