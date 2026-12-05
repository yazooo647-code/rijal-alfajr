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
        await pg.evaluate("openSettings()"); await pg.wait_for_timeout(300)
        await pg.evaluate("const m=document.querySelector('#st-mode'); const sc=m.closest('.modal')||m.closest('.sheet')||document.querySelector('.modal-body'); m.scrollIntoView({block:'center'})")
        await shot('st1'); M['st_mode']=await c('#st-mode button',0)
        print(M); await b.close()
asyncio.run(main())
