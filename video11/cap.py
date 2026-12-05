import asyncio, json
from playwright.async_api import async_playwright
UA='Mozilla/5.0 (Linux; Android 13; SM-A536B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Mobile Safari/537.36'
BASE='http://localhost:8766/index.html'; DSF=1080/390; M={}
async def ctx(b):
    c=await b.new_context(viewport={'width':390,'height':694},device_scale_factor=DSF,user_agent=UA,accept_downloads=True)
    for pat in ['**/announce.json*','**/goatcounter**','**/gc.zgo.at/**']: await c.route(pat, lambda r: r.fulfill(status=404, body=''))
    await c.add_init_script("sessionStorage.setItem('rf.twa','1')")
    return c
async def box(pg, sel, i=0):
    el=(await pg.query_selector_all(sel))[i]; await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(250)
    b=await el.bounding_box(); return [round(b['x']+b['width']/2), round(b['y']+b['height']/2)]
async def shot(pg, name): await pg.wait_for_timeout(350); await pg.screenshot(path=f'shots/{name}.jpg',type='jpeg',quality=92)
async def btn(pg, rx):
    h=await pg.evaluate_handle(f"Array.from(document.querySelectorAll('.modal button')).find(b=>/{rx}/.test(b.textContent))")
    el=h.as_element(); bb=await el.bounding_box(); return el,[round(bb['x']+bb['width']/2), round(bb['y']+bb['height']/2)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        A=await (await ctx(b)).new_page(); await A.goto(BASE); await A.wait_for_timeout(1200)
        await A.evaluate("""closeModal(); clearDemo(); S.mosque='مسجد النور'; S.imam='الشيخ أبو محمد'; S.imamAsked=true; S.registered=true; ensureQrKey();
          const names=['عمر الخطيب','حمزة الحلبي','يوسف المصري','بلال الشامي','أنس دياب','معاذ طيار','زيد البقاعي','خالد النجار','ليث العلي','سامر حداد','مصعب درويش','براء سليمان','قصي حمدان','جود الأحمد','كنان يوسف','أحمد سلام','يزن نجار','عبد الله زين','محمد كعدان','طه الشامي'];
          names.forEach((n,i)=>S.kids.push({id:'v'+i,name:n,phone:'',joined:'2026-12-01',no:i+1,group:''}));
          ['2026-12-01','2026-12-02','2026-12-03','2026-12-04'].forEach((d,j)=>S.att[d]=S.kids.filter((k,i)=>(i+j)%5).map(k=>k.id));
          S.startDate='2026-12-01'; save(); render()""")
        # ١. تذكير النسخة كل يومين
        await A.evaluate("localStorage.removeItem(LS_KEY+'.bkAsk'); localStorage.removeItem(LS_KEY+'.lastBk'); backupPrompt()")
        await shot(A,'s1'); _,M['s1']=await btn(A,'ابعت النسخة')
        await A.evaluate("closeModal(); openSettings()"); await A.wait_for_timeout(400)
        M['s0']=await box(A,'.modal [data-act=bk-share]'); await shot(A,'s0')
        async with A.expect_download() as dl: await A.evaluate("backupShare()")
        await (await dl.value).save_as('/tmp/sheikh.json')
        # المساعد يستورد
        B=await (await ctx(b)).new_page(); await B.goto(BASE); await B.wait_for_timeout(1400)
        await B.evaluate("closeModal(); openSettings()"); await B.wait_for_timeout(400)
        M['a0']=await box(B,'#st-import'); await shot(B,'a0')
        await B.set_input_files('#st-file','/tmp/sheikh.json'); await B.wait_for_timeout(500)
        el,M['a1']=await btn(B,'^استيراد$'); await shot(B,'a1'); await el.click(); await B.wait_for_timeout(500)
        await B.evaluate("closeModal(); UI.tab='att'; render(); window.scrollTo(0,0)"); await shot(B,'a2')
        # يوم غاب الشيخ: المساعد يسجّل الحضور
        await B.evaluate("lsSet(bkKey(), Date.now()); lsSet(LS_KEY+'.bkAsk', todayKey()); closeModal()")
        await B.evaluate("S.kids.push({id:'n1',name:'رامي الجديد',phone:'',joined:todayKey(),no:21,group:''}); save(); UI.viewDate=todayKey(); UI.tab='att'; render()")
        await B.evaluate("UI.draft=new Set(S.kids.slice(0,17).map(k=>k.id)); UI.draftDate=UI.viewDate; UI.dirty=true; render()")
        await B.evaluate("window.scrollTo(0,0)"); await B.wait_for_timeout(300)
        M['b0']=await box(B,'[data-act=save-att]'); await B.evaluate("window.scrollTo(0,0)"); await shot(B,'b0')
        await B.evaluate("closeModal(); saveAttendance()"); await B.wait_for_timeout(700); await B.evaluate("closeModal()")
        async with B.expect_download() as dl: await B.evaluate("backupShare()")
        await (await dl.value).save_as('/tmp/assistant.json')
        # الشيخ يرجع ويدمج
        await A.evaluate("lsSet(bkKey(), Date.now()); lsSet(LS_KEY+'.bkAsk', todayKey()); closeModal(); openSettings()"); await A.wait_for_timeout(400)
        M['m0']=await box(A,'.modal [data-act=merge-in]'); await shot(A,'m0')
        await A.click('.modal [data-act=merge-in]'); await A.wait_for_timeout(400)
        M['m1']=await box(A,'#mg-pick'); await shot(A,'m1')
        await A.set_input_files('#mg-file','/tmp/assistant.json'); await A.wait_for_timeout(600)
        M['m2']=await box(A,'#mg-go'); await shot(A,'m2')
        await A.click('#mg-go'); await A.wait_for_timeout(600)
        _,M['m3']=await btn(A,'ابعت النسخة للمشرف'); await shot(A,'m3')
        print(json.dumps(M)); json.dump(M,open('shots/meta.json','w'))
        await b.close()
asyncio.run(main())
