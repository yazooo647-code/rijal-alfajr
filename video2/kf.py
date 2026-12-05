import asyncio, sys
from playwright.async_api import async_playwright
KF=[(0,4),(1,9),(2,3.9),(3,4),(4,9.6),(5,6.5),(6,4.5),(6,7.5),(7,6),(9,5),(10,9),(11,4),(12,9),(14,6)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await (await b.new_context(viewport={'width':540,'height':960},device_scale_factor=1)).new_page()
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/video2/stage.html'); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(800)
        for k,(i,t) in enumerate(KF):
            await pg.evaluate(f"frame({i},{t})"); await pg.screenshot(path=f'kf{k:02d}.jpg',type='jpeg',quality=80)
        print(errs); await b.close()
asyncio.run(main())
