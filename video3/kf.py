import asyncio
from playwright.async_api import async_playwright
KF=[(0,3.5),(1,3),(2,3.6),(3,2.5),(3,5),(4,4),(5,4),(6,5)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await (await b.new_context(viewport={'width':540,'height':960})).new_page()
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/video3/stage.html?d='); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(800)
        for k,(i,t) in enumerate(KF):
            await pg.evaluate(f"frame({i},{t})"); await pg.screenshot(path=f'kf{k}.jpg',type='jpeg',quality=80)
        print(errs); await b.close()
asyncio.run(main())
