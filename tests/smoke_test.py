"""Headless-Smoke-Test: Menü, Wellenmodus, Pause, Reaktionstest.

Three.js kommt aus vendor/, das CDN wird absichtlich blockiert (Offline-Start prüfen).
Screenshots landen in tests/shots/.
"""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHOTS = ROOT / 'tests' / 'shots'; SHOTS.mkdir(exist_ok=True)
URL = (ROOT / 'index.html').as_uri() + '?test'


async def shot(pg, name):
    await pg.screenshot(path=str(SHOTS / name))


async def main():
    problems = []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        pg = await b.new_page(viewport={'width': 1280, 'height': 720})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: errs.append('console:' + m.text) if m.type == 'error' and 'fonts.g' not in m.text else None)
        await pg.route('**/cdnjs.cloudflare.com/**', lambda r: r.abort())
        await pg.goto(URL)
        await pg.wait_for_timeout(1500)
        await shot(pg, '1_menu.png')

        # --- Wellenmodus: 6 s ohne Gegenwehr, wie viele Leben gehen verloren?
        await pg.click('#start')
        await pg.mouse.move(640, 330)
        await pg.wait_for_timeout(6000)
        lives = (await pg.evaluate('__ra.info()'))['lives']
        print(f'Wellenmodus: nach 6 s ohne Gegenwehr {5 - lives} Leben verloren')
        await shot(pg, '2_play.png')
        for i in range(10):
            await pg.mouse.move(300 + i * 70, 300 + (i % 3) * 30)
            await pg.mouse.down(); await pg.mouse.up()
            await pg.wait_for_timeout(120)
        await shot(pg, '3_shots.png')
        await pg.keyboard.down('Space'); await pg.wait_for_timeout(800)
        await shot(pg, '4_duck.png')
        await pg.keyboard.up('Space')

        # --- Pause mit Empfindlichkeitsregler, Wert muss im Menü übernommen werden
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
        await pg.fill('#sens2', '1.7')
        await pg.dispatch_event('#sens2', 'input')
        await shot(pg, '5_pause.png')
        await pg.click('#quit'); await pg.wait_for_timeout(300)
        menu_val = await pg.input_value('#sens')
        if menu_val != '1.7':
            problems.append(f'Empfindlichkeit nicht synchron (Menü: {menu_val})')

        # --- Optionen: Leistungsmodus muss in beiden Menüs gleich stehen und gespeichert werden
        await pg.check('#perf')
        if not await pg.is_checked('#perf2'):
            problems.append('Leistungsmodus nicht synchron')
        saved = await pg.evaluate("JSON.parse(localStorage.getItem('reflexArenaOpts')||'{}')")
        if not saved.get('perf') or not saved.get('raw'):
            problems.append(f'Optionen nicht gespeichert: {saved}')
        await pg.uncheck('#perf')
        await pg.keyboard.press('KeyF'); await pg.wait_for_timeout(700)
        fps = await pg.inner_text('#fps')
        print('FPS-Anzeige:', fps)
        if 'FPS' not in fps:
            problems.append('FPS-Anzeige fehlt')
        await pg.keyboard.press('KeyF')

        # --- Reaktionstest per Auto-Aim komplett durchspielen
        await pg.click('#startRT')
        info = await pg.evaluate('__ra.info()')
        if info['mode'] != 'reaction':
            problems.append('Reaktionsmodus startet nicht')
        hit = 0
        for _ in range(2000):
            info = await pg.evaluate('__ra.info()')
            if info['state'] != 'play':
                break
            t = await pg.evaluate('__ra.targets()')
            if t:
                await pg.mouse.move(t[0]['x'], t[0]['y'] + 4)
                await pg.mouse.down(); await pg.mouse.up()
                hit += 1
                if hit == 3:
                    await shot(pg, '6_reaction.png')
            await pg.wait_for_timeout(40)
        await pg.wait_for_timeout(1200)
        await shot(pg, '7_reaction_result.png')
        s = info['stats']
        print(f"Reaktionstest: {s['kills']} Treffer, {s['missed']} verpasst, Schüsse {s['shots']}, "
              f"Reaktionen (ms, erste 8): {s['reactions'][:8]}")
        print('Auswertung:', (await pg.inner_text('#stats')).replace('\n', ' | '))
        if s['kills'] < 15:
            problems.append('Reaktionstest: zu wenige Ziele')
        hist = await pg.evaluate("JSON.parse(localStorage.getItem('reflexArenaHistory')||'[]')")
        print('Verlaufseinträge:', len(hist))
        if not hist:
            problems.append('Verlauf wurde nicht gespeichert')

        print('Fehler:', errs or 'keine')
        await b.close()
    problems += errs
    if problems:
        print('PROBLEME:', problems); sys.exit(1)
    print('OK')

asyncio.run(main())
