import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=await b.new_context(viewport={'width':390,'height':844})
        await c.route('**/announce.json*', lambda r: r.fulfill(status=404, body=''))
        A=await c.new_page(); errs=[]; A.on('pageerror',lambda e:errs.append(str(e)))
        await A.goto('http://localhost:8765/app.html'); await A.wait_for_timeout(800)
        await A.evaluate("closeModal(); clearDemo(); S.imam='x'; S.imamAsked=true; for(let i=1;i<=126;i++) S.kids.push({id:'k'+i,name:'ولد '+i,phone:'',joined:todayKey(),no:i,group:''}); save(); render()")
        B=await c.new_page(); B.on('pageerror',lambda e:errs.append(str(e)))
        await B.goto('http://localhost:8765/app.html'); await B.wait_for_timeout(900)
        # B يضيف 30 ولد عبر الاستيراد
        await B.evaluate("UI.imp={rows:[['الاسم']].concat(Array.from({length:30},(_, i)=>['جديد '+i])),ncol:1,header:true,roles:['name'],grp:''}; importAdd()")
        await A.wait_for_timeout(500)
        print('A sees after storage event:', await A.evaluate("S.kids.length"))
        # محاكاة نسخة قديمة ما وصلها الحدث: نرجّع A لحالة قديمة بالذاكرة
        await A.evaluate("S = JSON.parse(lastRaw); S.kids = S.kids.slice(0,126); lastRaw = JSON.stringify(S)")
        # A يحفظ «الكل حاضر»
        await A.evaluate("UI.tab='att'; UI.viewDate=todayKey(); UI.draft=new Set(S.kids.map(k=>k.id)); UI.draftDate=UI.viewDate; UI.dirty=true; saveAttendance()")
        await A.wait_for_timeout(400)
        print('stored kids:', await A.evaluate("JSON.parse(localStorage.getItem(LS_KEY)).kids.length"), 'att today:', await A.evaluate("JSON.parse(localStorage.getItem(LS_KEY)).att[todayKey()].length"))
        # B يحذف ولد، A يعدّل اسم ولد آخر بنفس الوقت
        await B.evaluate("syncFromStorage(); S.kids=S.kids.filter(k=>k.id!=='k5'); save()")
        await A.evaluate("S = JSON.parse(lastRaw); S.kids.find(k=>k.id==='k7').name='معدّل'; save()")  # A stale-ish: lastRaw before B deletion
        st=await A.evaluate("JSON.parse(localStorage.getItem(LS_KEY))")
        print('k5 deleted:', not any(k['id']=='k5' for k in st['kids']), 'k7 name:', [k['name'] for k in st['kids'] if k['id']=='k7'], 'count', len(st['kids']))
        print('errors', errs); await b.close()
asyncio.run(main())
