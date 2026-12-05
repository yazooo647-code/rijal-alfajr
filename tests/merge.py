import asyncio, json
from playwright.async_api import async_playwright
async def phone(b):
    c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2)
    await c.route('**/announce.json*', lambda r: r.fulfill(status=404, body=''))
    pg=await c.new_page(); pg.errs=[]; pg.on('pageerror',lambda e:pg.errs.append(str(e)))
    await pg.goto('http://localhost:8765/app.html'); await pg.wait_for_timeout(800); await pg.evaluate("closeModal()")
    return pg
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        A=await phone(b)
        await A.evaluate("""clearDemo(); S.imam='الشيخ'; S.imamAsked=true; S.mosque='مسجد الخير'; ensureQrKey();
          for(let i=1;i<=50;i++) S.kids.push({id:'k'+i,name:'ولد '+i,phone:'',joined:'2026-12-01',no:i,group:''});
          ['2026-12-01','2026-12-02','2026-12-03'].forEach(d=>S.att[d]=S.kids.slice(0,40).map(k=>k.id)); save()""")
        snap=await A.evaluate("JSON.stringify(S)")
        B=await phone(b)
        await B.evaluate(f"S=upgradeState(Object.assign(defaultState(), JSON.parse({json.dumps(snap)}))); save()")
        await B.evaluate("""S.kids.push({id:'b1',name:'سامر جديد',phone:'',joined:'2026-12-04',no:51,group:''},{id:'b2',name:'ليث جديد',phone:'',joined:'2026-12-04',no:52,group:''},{id:'b3',name:'عمر جديد',phone:'',joined:'2026-12-04',no:53,group:''});
          S.kids.find(k=>k.id==='k3').phone='963933111222'; S.att['2026-12-04']=S.kids.slice(0,30).map(k=>k.id).concat(['b1','b2','b3']); save()""")
        await A.evaluate("""S.kids.push({id:'a1',name:'سامر جديد',phone:'',joined:'2026-12-04',no:51,group:''},{id:'a2',name:'زيد',phone:'',joined:'2026-12-04',no:52,group:''}); S.att['2026-12-03'].push('a1'); save()""")
        bfile=await B.evaluate("JSON.stringify(S)")
        open('/tmp/imptest/B.json','w').write(bfile)
        await A.evaluate("render(); openSettings()"); await A.wait_for_timeout(300)
        await A.click('[data-act=merge-in]'); await A.wait_for_timeout(300)
        await A.set_input_files('#mg-file','/tmp/imptest/B.json'); await A.wait_for_timeout(500)
        await A.screenshot(path='/home/claude/merge-preview.png')
        await A.click('#mg-go'); await A.wait_for_timeout(500)
        st=json.loads(await A.evaluate("JSON.stringify(S)"))
        nos=[k['no'] for k in st['kids']]
        print('A kids', len(st['kids']), 'dup nos', len(nos)-len(set(nos)), 'day4', len(st['att'].get('2026-12-04',[])), 'day3', len(st['att']['2026-12-03']), 'k3 phone', [k['phone'] for k in st['kids'] if k['id']=='k3'])
        afile=json.dumps(st); open('/tmp/imptest/A.json','w').write(afile)
        await B.evaluate("render(); openSettings()"); await B.wait_for_timeout(300)
        await B.click('[data-act=merge-in]'); await B.wait_for_timeout(300)
        await B.set_input_files('#mg-file','/tmp/imptest/A.json'); await B.wait_for_timeout(500)
        await B.click('#mg-go'); await B.wait_for_timeout(500)
        sb=json.loads(await B.evaluate("JSON.stringify(S)"))
        names=lambda s: sorted(k['name'] for k in s['kids'])
        print('B kids', len(sb['kids']), 'same names as A:', names(sb)==names(st), 'att equal per day:', all(len(set(st['att'][d]))==len(set(sb['att'].get(d,[]))) for d in st['att']))
        print('errors', A.errs, B.errs); await b.close()
asyncio.run(main())
