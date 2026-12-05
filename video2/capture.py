import asyncio, json, urllib.parse
from playwright.async_api import async_playwright
CSS=open('/home/claude/video/fonts/fonts.css').read()+"\n#toast{display:none!important} .confetti{display:none!important} *{animation:none!important;transition:none!important}"
URL='file:///home/claude/rijal-alfajr.html'
M={}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        async def newpage():
            ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=3)
            pg=await ctx.new_page()
            await pg.add_init_script("window.open=(u)=>{window.__opened=u}")
            await pg.goto(URL); await pg.add_style_tag(content=CSS); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(700)
            return pg
        async def c(pg,sel,i=0):
            bb=await pg.locator(sel).nth(i).bounding_box(); return [round(bb['x']+bb['width']/2),round(bb['y']+bb['height']/2)]
        async def shot(pg,name,full=False):
            await pg.wait_for_timeout(250); await pg.screenshot(path=f'shots/{name}.jpg',type='jpeg',quality=92,full_page=full)
        pg=await newpage()
        # A ترحيب
        await shot(pg,'w0'); M['w_in']=await c(pg,'#imam-name'); M['w_save']=await c(pg,'#imam-form [type=submit]')
        await pg.fill('#imam-name','الشيخ عبد الله'); await shot(pg,'w1')
        await pg.click('#imam-form [type=submit]'); await pg.wait_for_timeout(300); await pg.evaluate("window.scrollTo(0,0)")
        await shot(pg,'d0'); M['d_clear']=await c(pg,'.demo-banner [data-act=clear-demo]')
        await pg.click('.demo-banner [data-act=clear-demo]'); await shot(pg,'d1'); M['d_yes']=await c(pg,'[data-act=cf-yes]')
        await pg.click('[data-act=cf-yes]'); await pg.wait_for_timeout(300); await shot(pg,'e0')
        M['e_add']=await c(pg,'.sec-actions [data-act=add-kid]')
        # B إضافة ولد
        await pg.click('.sec-actions [data-act=add-kid]'); await shot(pg,'k0')
        M['k_name']=await c(pg,'#kid-name'); M['k_phone']=await c(pg,'#kid-phone'); M['k_save']=await c(pg,'#kid-form [type=submit]')
        await pg.fill('#kid-name','خالد سامر'); await pg.fill('#kid-phone','0933 123 456'); await shot(pg,'k1')
        await pg.click('#kid-form [type=submit]'); await pg.wait_for_timeout(300); await shot(pg,'k2')
        for nm,ph in [('عبد الرحمن أحمد','0944 222 333'),('يوسف محمود','0955 444 555'),('عمر حسان','0966 777 888'),('بلال ياسر','')]:
            await pg.evaluate(f"()=>{{S.kids.push({{id:uid(),name:'{nm}',phone:normPhone('{ph}'),joined:todayKey()}});save();render();}}")
        await pg.wait_for_timeout(300)
        # C بداية الحملة
        await shot(pg,'c0'); M['c_set']=await c(pg,'[data-act=set-start]')
        await pg.click('[data-act=set-start]'); await shot(pg,'c1'); M['c_ok']=await c(pg,'#sd-ok')
        await pg.click('#sd-ok'); await pg.wait_for_timeout(500); await shot(pg,'c2')
        M['c_day']=await c(pg,'.day-row',await pg.locator('.day-row').count()-1)
        await pg.locator('.day-row').last.click(); await pg.wait_for_timeout(400); await pg.evaluate("window.scrollTo(0,0)"); await shot(pg,'p0')
        rows=pg.locator('.kid-row')
        M['p_taps']=[await c(pg,'.kid-row .check',i) for i in range(3)]
        for i in range(3): await rows.nth(i).click(); await pg.wait_for_timeout(80)
        await shot(pg,'p1'); M['p_save']=await c(pg,'[data-act=save-att]')
        await pg.click('[data-act=save-att]'); await pg.wait_for_timeout(500); await shot(pg,'p2')
        # بقية الأيام الناقصة عشوائياً
        await pg.evaluate("""()=>{const ids=S.kids.map(k=>k.id);missingDays().forEach((d,j)=>{S.att[d]=ids.filter((x,i)=>(i+j)%4!==3)});syncAchievements();save();UI.viewDate=todayKey();UI.draft=null;render();window.scrollTo(0,0);}""")
        await pg.wait_for_timeout(300)
        # D حضور اليوم
        await shot(pg,'a0'); M['a_taps']=[await c(pg,'.kid-row .check',i) for i in range(3)]
        for i in range(3):
            await rows.nth(i).click(); await shot(pg,f'a{i+1}')
        M['a_save']=await c(pg,'[data-act=save-att]')
        await pg.click('[data-act=save-att]'); await pg.wait_for_timeout(900); await shot(pg,'n0')
        M['n_send']=await c(pg,'[data-nt]')
        href=await pg.locator('[data-nt]').first.get_attribute('href'); M['msg']=urllib.parse.unquote(href.split('text=')[1])
        await pg.locator('[data-nt]').first.click(); await pg.wait_for_timeout(900); await shot(pg,'n1')
        await pg.evaluate("document.querySelector('.modal').scrollTop=600"); await shot(pg,'n2')
        M['n_bc']=await c(pg,'[data-act=bc-help]'); M['n_bcsend']=await c(pg,'.bc-box a')
        await pg.click('[data-act=bc-help]'); await pg.wait_for_timeout(300); await shot(pg,'b0')
        await pg.click('[data-act=modal-x] >> nth=0'); await pg.wait_for_timeout(300)
        await pg.evaluate("window.scrollTo(0,0)"); await shot(pg,'a5'); M['a_pick']=await c(pg,'[data-act=day-pick]'); M['a_notify']=await c(pg,'[data-act=notify]')
        # F الإعدادات
        await pg.click('.tabs [data-act=settings]'); await pg.wait_for_timeout(300); await shot(pg,'s0')
        await pg.evaluate("document.querySelector('.modal').scrollTop=560"); await shot(pg,'s1')
        await pg.evaluate("document.querySelector('.modal').scrollTop=5000"); await shot(pg,'s2')
        M['s_export']=await c(pg,'#st-export')
        await pg.click('[data-act=modal-x] >> nth=0')
        # G المشاركة
        await pg.click('[data-tab=certs]'); await pg.wait_for_timeout(300); await pg.evaluate("window.scrollTo(0,document.body.scrollHeight)"); await shot(pg,'sh0')
        M['sh_btn']=await c(pg,'.cr-share')
        # E الشهادة (بيانات تجريبية)
        pg2=await newpage()
        await pg2.evaluate("()=>{S.imam='الشيخ عبد الله';S.imamAsked=true;save()}"); await pg2.click('[data-act=modal-x] >> nth=0')
        r2=pg2.locator('.kid-row')
        for i in range(await r2.count()):
            t=await r2.nth(i).inner_text()
            if 'حمزة' in t: await r2.nth(i).click()
        await pg2.click('[data-act=save-att]'); await pg2.wait_for_timeout(1300); await shot(pg2,'z0'); M['z_open']=await c(pg2,'#modal-root [data-act=open-cert]')
        await pg2.click('#modal-root [data-act=open-cert]'); await pg2.wait_for_timeout(800); await pg2.evaluate("fitCert()"); await shot(pg2,'z1')
        await pg2.evaluate("window.scrollTo(0,300)"); await shot(pg2,'z2'); M['z_ivory']=await c(pg2,'[data-t=ivory]'); M['z_print']=await c(pg2,'[data-act=print]'); M['z_wa']=await c(pg2,'[data-act=wa]')
        await pg2.click('[data-t=ivory]'); await pg2.wait_for_timeout(500); await pg2.evaluate("fitCert();window.scrollTo(0,300)"); await shot(pg2,'z3')
        await pg2.click('[data-t=night]')
        await pg2.click('[data-tab=kids]'); await pg2.locator('.kcard',has_text='عمر').click(); await pg2.wait_for_timeout(700)
        await pg2.add_style_tag(content='.tabs{display:none!important}'); await shot(pg2,'kp',True); M['kpH']=await pg2.evaluate("document.documentElement.scrollHeight")
        json.dump(M,open('shots/meta.json','w'),ensure_ascii=False,indent=0)
        print(json.dumps(M,ensure_ascii=False)[:1500]); await b.close()
asyncio.run(main())
