import asyncio, json, glob
from playwright.async_api import async_playwright
files=sorted(glob.glob('/tmp/imptest/*.*')+glob.glob('/tmp/imptest/lo/*'))
files=[f for f in files if not f.endswith('.py')]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=await b.new_page()
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/rijal-alfajr.html'); await pg.wait_for_timeout(800)
        await pg.evaluate("closeModal&&closeModal(); clearDemo&&clearDemo(); S.demo=false;")
        for f in files:
            data=list(open(f,'rb').read())
            r=await pg.evaluate("""async ([d,n])=>{ try{ const file=new File([new Uint8Array(d)], n.split('/').pop()); const rows=await readTable(file); importMap(rows); const l=importList(); return {roles:UI.imp.roles, header:UI.imp.header, n:l.out.length, s:l.out.slice(0,3), last:l.out[l.out.length-1]}; }catch(e){ return {err:e.message} } }""",[data,f])
            print(f.split('/')[-1], json.dumps(r,ensure_ascii=False))
        print('pageerrors',errs)
        await b.close()
asyncio.run(main())
