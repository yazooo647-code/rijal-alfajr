import asyncio, subprocess, sys, os, time
from playwright.async_api import async_playwright
scenes=[int(x) for x in sys.argv[1].split(',')]; wa=sys.argv[2] if len(sys.argv)>2 else ''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await (await b.new_context(viewport={'width':540,'height':960},device_scale_factor=2)).new_page()
        url='file:///home/claude/video/stage.html'+(('?wa='+wa) if wa else '')
        await pg.goto(url); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(800)
        durs=await pg.evaluate("SC.map(s=>s[1])")
        for i in scenes:
            n=round(durs[i]*30); tmp=f'out/s{i}.tmp.mp4'; t0=time.time()
            ff=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-',
               '-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','30','-movflags','+faststart',tmp],stdin=subprocess.PIPE)
            for k in range(n):
                await pg.evaluate(f"frame({i},{k/30})")
                ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
            ff.stdin.close(); rc=ff.wait()
            if rc==0: os.replace(tmp,f'out/s{i}.mp4')
            print(f'scene {i}: {n} frames, {time.time()-t0:.0f}s rc={rc}',flush=True)
        await b.close()
asyncio.run(main())
