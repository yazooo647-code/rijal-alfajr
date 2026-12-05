import asyncio
from playwright.async_api import async_playwright
KF=[(0,.6),(0,2),(0,4),(1,3),(2,2.6),(3,2.5),(4,2.4),(5,3.4),(6,4.4),(7,3),(8,4.5)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await (await b.new_context(viewport={'width':540,'height':675},device_scale_factor=1)).new_page()
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/video5/stage.html'); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(900)
        for k,(i,t) in enumerate(KF):
            await pg.evaluate(f"frame({i},{t})"); await pg.screenshot(path=f'kf{k:02d}.jpg',type='jpeg',quality=85)
        print(errs); await b.close()
asyncio.run(main())
