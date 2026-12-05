import asyncio, json
from playwright.async_api import async_playwright
UA='Mozilla/5.0 (Linux; Android 13; SM-A536B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Mobile Safari/537.36'
BASE='http://localhost:8766/'
DSF=1080/390
M={}
async def box(pg, sel):
    b=await (await pg.query_selector(sel)).bounding_box(); return [round(b['x']+b['width']/2), round(b['y']+b['height']/2)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=await b.new_context(viewport={'width':390,'height':694},device_scale_factor=DSF,user_agent=UA,permissions=['clipboard-read','clipboard-write'])
        await c.route('**/announce.json*', lambda r: r.fulfill(status=404, body=''))
        await c.route('**/goatcounter**', lambda r: r.fulfill(status=204, body=''))
        await c.route('**/gc.zgo.at/**', lambda r: r.fulfill(status=204, body=''))
        pg=await c.new_page()
        await pg.goto(BASE+'index.html'); await pg.wait_for_timeout(900)
        await pg.evaluate("""closeModal(); S.demo=false; S.kids.forEach(k=>{delete k.demo}); S.mosque='مسجد النور'; S.imam='الشيخ أبو محمد'; S.imamAsked=true; S.registered=true;
 const names=['عمر الخطيب','حمزة الحلبي','يوسف المصري','بلال الشامي','أنس دياب','معاذ طيار','زيد البقاعي','خالد النجار','ليث العلي','سامر حداد','مصعب درويش','براء سليمان','قصي حمدان','جود الأحمد','كنان يوسف'];
 const T=todayKey(); names.forEach((n,i)=>S.kids.push({id:'v'+i,name:n,phone:'',joined:S.kids[0].joined,no:nextNo(),group:''}));
 Object.keys(S.att).forEach(d=>{ if(Array.isArray(S.att[d])) names.forEach((n,i)=>{ if((i+d.length+parseInt(d.slice(-2)))%4) S.att[d].push('v'+i); }); });
 save(); render(); window.scrollTo(0,0)""")
        await pg.wait_for_timeout(500); await pg.screenshot(path='shots/w00.jpg',type='jpeg',quality=92)
        await pg.wait_for_timeout(500)
        # مرّر لحتى يبين الشريط الأصفر
        await pg.evaluate("document.querySelector('[data-act=to-app]').closest('.alert-banner').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(400)
        await pg.screenshot(path='shots/w0.jpg',type='jpeg',quality=92); M['w0']=await box(pg,'[data-act=to-app]')
        await pg.click('[data-act=to-app]'); await pg.wait_for_timeout(700)
        await pg.screenshot(path='shots/w1.jpg',type='jpeg',quality=92); M['w1']=await box(pg,'#ta-pack')
        await pg.click('#ta-pack'); await pg.wait_for_timeout(700)
        await pg.screenshot(path='shots/w2.jpg',type='jpeg',quality=92); M['w2']=await box(pg,'#ta-dl')
        code=await pg.evaluate("navigator.clipboard.readText()")
        dl=await c.new_page(); await dl.goto(BASE+'download/index.html'); await dl.wait_for_timeout(900)
        await dl.screenshot(path='shots/d0.jpg',type='jpeg',quality=92); M['d0']=await box(dl,'#apk')
        # التطبيق
        c2=await b.new_context(viewport={'width':390,'height':694},device_scale_factor=DSF,user_agent=UA,permissions=['clipboard-read','clipboard-write'])
        await c2.add_init_script("sessionStorage.setItem('rf.twa','1')")
        await c2.route('**/announce.json*', lambda r: r.fulfill(status=404, body=''))
        a=await c2.new_page(); await a.goto(BASE+'index.html'); await a.wait_for_timeout(1400)
        await a.evaluate(f"navigator.clipboard.writeText({json.dumps(code)})")
        await a.screenshot(path='shots/a0.jpg',type='jpeg',quality=92); M['a0']=await box(a,'#tw-paste')
        await a.click('#tw-paste'); await a.wait_for_timeout(700)
        await a.screenshot(path='shots/a1.jpg',type='jpeg',quality=92)
        btn=await a.evaluate_handle("Array.from(document.querySelectorAll('.modal button')).find(b=>/استيراد البيانات/.test(b.textContent))")
        bb=await btn.bounding_box(); M['a1']=[round(bb['x']+bb['width']/2),round(bb['y']+bb['height']/2)]
        await btn.click(); await a.wait_for_timeout(500)
        await a.screenshot(path='shots/a2.jpg',type='jpeg',quality=92)
        await a.wait_for_timeout(300); await a.evaluate("window.scrollTo(0,0)")
        print(json.dumps(M)); json.dump(M,open('shots/meta.json','w'))
        await b.close()
asyncio.run(main())
