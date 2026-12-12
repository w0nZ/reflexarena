import asyncio, os, pathlib
ROOT=pathlib.Path(__file__).resolve().parent.parent
SHOTS=ROOT/'tests'/'shots'; SHOTS.mkdir(exist_ok=True)
LOCAL=ROOT/'node_modules/three/build/three.min.js'
from playwright.async_api import async_playwright
THREE=LOCAL.read_bytes() if LOCAL.exists() else None
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':1280,'height':720})
        errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.on('console',lambda m:errs.append('console:'+m.text) if m.type=='error' else None)
        if THREE: await pg.route('**/three.min.js',lambda r:r.fulfill(body=THREE,content_type='application/javascript'))
        await pg.goto((ROOT/'index.html').as_uri())
        await pg.wait_for_timeout(1500)
        await pg.screenshot(path=str(SHOTS)+'/1_menu.png')
        await pg.click('#start')
        await pg.mouse.move(640,330)
        await pg.wait_for_timeout(6000)
        await pg.screenshot(path=str(SHOTS)+'/2_play.png')
        # shoot a bunch around
        for i in range(10):
            await pg.mouse.move(300+i*70,300+(i%3)*30); await pg.mouse.down(); await pg.mouse.up(); await pg.wait_for_timeout(120)
        await pg.screenshot(path=str(SHOTS)+'/3_shots.png')
        await pg.keyboard.down('Space'); await pg.wait_for_timeout(800)
        await pg.screenshot(path=str(SHOTS)+'/4_duck.png')
        await pg.keyboard.up('Space')
        await pg.wait_for_timeout(30000)
        await pg.screenshot(path=str(SHOTS)+'/5_later.png')
        print('Fehler:',errs or 'keine')
        await b.close()
asyncio.run(main())
