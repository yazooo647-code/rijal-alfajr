import asyncio,sys
from playwright.async_api import async_playwright
pts=[tuple(map(float,x.split(':'))) for x in sys.argv[1].split(',')]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await (await b.new_context(viewport={'width':540,'height':960})).new_page()
        await pg.goto('file:///home/claude/video11/stage.html'); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(800)
        for k,(i,t) in enumerate(pts):
            await pg.evaluate(f"frame({int(i)},{t})"); await pg.screenshot(path=f'kf{k}.jpg',type='jpeg',quality=85)
        await b.close()
asyncio.run(main())
