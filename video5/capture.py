import asyncio, json
from playwright.async_api import async_playwright
CSS=open('/home/claude/video/fonts/fonts.css').read()+"\n.confetti{display:none!important} *{animation:none!important;transition:none!important}"
URL='file:///home/claude/rijal-alfajr.html'
M={}
SEED="""()=>{closeModal(); clearDemo(); S.demo=false; S.mosque='مسجد ببيلا الكبير'; S.imam='الشيخ عبد الله'; S.imamAsked=true; S.startDate=addDays(todayKey(),-12);
 const names=['خالد سامر','عمر يوسف','حمزة باسل','عبد الرحمن أحمد','بلال النجار','يوسف قدّور','زيد المصري','مصعب درويش','ليث الشامي','ياسر ديب','طارق الخطيب','سعد البكري'];
 S.groups=[{id:'g1',name:'الأشبال'},{id:'g2',name:'الفتيان'}];
 names.forEach((n,i)=>S.kids.push({id:'k'+i,name:n,phone:i%3?'0933'+(200000+i*137):'',joined:addDays(todayKey(),-[50,48,45,38,35,33,30,28,25,22,18,15][i]),no:i+1,group:i<7?'g1':(i<10?'g2':'')}));
 for(let a=50;a>=1;a--){const d=addDays(todayKey(),-a); S.att[d]=S.kids.filter((k,i)=> d>=k.joined && (i<2 ? true : (a*7+i*3)%11!==0)).map(k=>k.id);} 
 syncAchievements(); save(); UI.viewDate=todayKey(); UI.draft=null; UI.tab='att'; render(); window.scrollTo(0,0);}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2)
        pg=await ctx.new_page(); await pg.add_init_script("window.open=(u)=>{window.__opened=u}")
        await pg.goto(URL); await pg.add_style_tag(content=CSS); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(700)
        await pg.evaluate(SEED); await pg.wait_for_timeout(300)
        async def c(sel,i=0):
            bb=await pg.locator(sel).nth(i).bounding_box(); return [round(bb['x']+bb['width']/2),round(bb['y']+bb['height']/2)]
        async def shot(name, full=False):
            await pg.wait_for_timeout(250); await pg.screenshot(path=f'shots/{name}.jpg',type='jpeg',quality=92,full_page=full)
        # 1 import
        await pg.evaluate("UI.tab='kids';render();window.scrollTo(0,0)"); await shot('k0'); M['k_imp']=await c('[data-act=imp]')
        await pg.evaluate("importForm()"); await pg.set_input_files('#imp-file','names.xlsx'); await pg.wait_for_timeout(600)
        await pg.click('[data-act=imp-col][data-c="2"]'); await pg.wait_for_timeout(200)
        await pg.evaluate("$('#toast').classList.remove('show')"); await shot('i0'); M['i_add']=await c('[data-act=imp-add]')
        await pg.evaluate("closeModal(); UI.imp=null")
        # 2 groups select
        await pg.evaluate("UI.sel=new Set(['k3','k4','k5']); render(); window.scrollTo(0,0)"); await shot('g0')
        M['g_move']=await c('[data-act=sel-move]')
        await pg.evaluate("moveForm()"); await shot('g1'); M['g_pick']=await c('[data-act=move-to]',0)
        await pg.evaluate("closeModal(); UI.sel=null")
        # 3 attendance + search
        await pg.evaluate("UI.tab='att'; UI.grp='g1'; UI.draft=null; render(); window.scrollTo(0,0)"); await pg.evaluate("window.scrollTo(0, document.querySelector('.daycount').getBoundingClientRect().top+scrollY-12)"); await shot('a0')
        M['a_all']=await c('[data-act=all]'); M['a_q']=await c('#q'); M['a_row']=await c('.kid-row',4)
        await pg.fill('#q','5'); await pg.wait_for_timeout(200); await pg.evaluate("$('#toast').classList.remove('show')"); await pg.evaluate("window.scrollTo(0, document.querySelector('.daycount').getBoundingClientRect().top+scrollY-12)"); await shot('a1')
        await pg.press('#q','Enter'); await pg.wait_for_timeout(250); await pg.evaluate("document.activeElement.blur()"); await pg.evaluate("window.scrollTo(0, document.querySelector('.daycount').getBoundingClientRect().top+scrollY-12)"); await shot('a2')
        await pg.click('[data-act=all]'); await pg.wait_for_timeout(250); await pg.evaluate("window.scrollTo(0, document.querySelector('.daycount').getBoundingClientRect().top+scrollY-12)"); await shot('a3')
        M['a_save']=await c('[data-act=save-att]')
        await pg.evaluate("$('#toast').classList.remove('show')")
        await pg.click('[data-act=save-att]'); await pg.wait_for_timeout(900); await pg.evaluate("$('#toast').classList.remove('show')"); await shot('n0')
        M['n_send']=await c('[data-nt]')
        await pg.evaluate("closeModal(); UI.grp='all'")
        # 5 board + kid
        await pg.evaluate("UI.tab='kids';render();window.scrollTo(0,0)"); await shot('b0')
        await pg.evaluate("go({tab:'kids',kidId:'k4'})"); await pg.wait_for_timeout(300); await pg.evaluate("window.scrollTo(0,0)"); await shot('kp')
        # 6 certs
        await pg.evaluate("UI.kidId=null;UI.tab='certs';render();window.scrollTo(0,0)"); await shot('c0'); M['c_all']=await c('[data-act=print-all]')
        await pg.evaluate("go({tab:'certs',certKid:'k0'})"); await pg.wait_for_timeout(500); await pg.evaluate("window.scrollTo(0,0)"); await shot('c1')
        # 7 privacy
        await pg.evaluate("UI.certKid=null;render();openSettings()"); await pg.wait_for_timeout(300); await shot('p0')
        json.dump(M,open('shots/meta.json','w')); print(M)
        await b.close()
asyncio.run(main())
