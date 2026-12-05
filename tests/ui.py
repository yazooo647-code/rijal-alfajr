import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await (await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2)).new_page()
        await pg.goto('file:///home/claude/rijal-alfajr.html'); await pg.wait_for_timeout(800)
        await pg.evaluate("closeModal(); clearDemo(); S.demo=false; ['خالد','سامر'].forEach((n,i)=>S.kids.push({id:'x'+i,name:n,phone:'',joined:todayKey(),no:i+1,group:''})); save(); UI.tab='kids'; render(); importForm()")
        await pg.set_input_files('#imp-file','/tmp/imptest/a_utf8.csv'); await pg.wait_for_timeout(500)
        await pg.screenshot(path='/tmp/imptest/ui1.png')
        print(await pg.evaluate("JSON.stringify(importList().out.map(x=>[x.no,x.name]))"))
        await pg.select_option('.irole[data-c="2"]','') ; await pg.wait_for_timeout(200)
        print(await pg.evaluate("JSON.stringify(UI.imp.roles)"))
        await pg.click('[data-act=imp-add]'); await pg.wait_for_timeout(300)
        print(await pg.evaluate("JSON.stringify(S.kids.map(k=>[k.no,k.name,k.phone]))"))
        await b.close()
asyncio.run(main())
