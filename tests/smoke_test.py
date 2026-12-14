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
        # Start mit 5 Herzen (2 Werkstatt-Stufen), damit der Ablauf-Test nicht vorzeitig stirbt
        await pg.add_init_script("if(!localStorage.getItem('reflexArenaMeta'))localStorage.setItem('reflexArenaMeta',JSON.stringify({chips:0,up:{heart:2}}))")
        await pg.goto(URL)
        await pg.wait_for_timeout(1500)
        await shot(pg, '1_menu.png')

        # --- Musik: vor der ersten Interaktion still, danach Menü-Stimmung mit 100 BPM
        m = await pg.evaluate('__ra.music()')
        if m['running']:
            problems.append('Musik läuft vor der ersten Interaktion')
        await pg.mouse.click(20, 700); await pg.wait_for_timeout(400)
        m = await pg.evaluate('__ra.music()')
        print(f"Musik Menü: läuft={m['running']}, Stimmung={m['mood']}, {m['bpm']} BPM")
        if not m['running'] or m['mood'] != 'menu' or m['bpm'] != 100:
            problems.append(f'Menümusik falsch: {m}')

        # --- Wellenmodus: 6 s ohne Gegenwehr, wie viele Leben gehen verloren?
        await pg.click('#openArcade'); await pg.click('#start')
        await pg.mouse.move(640, 330)
        for _ in range(60):   # Start-Countdown (3 s) abwarten
            if (await pg.evaluate('__ra.info()'))['waveState'] == 'active': break
            await pg.wait_for_timeout(100)
        seen = set()
        for _ in range(30):
            for t in await pg.evaluate("__ra.targets().map(t=>t.type+(t.passive?'-popup':''))"):
                seen.add(t)
            await pg.wait_for_timeout(200)
        info = await pg.evaluate('__ra.info()')
        print(f"Wellenmodus: nach 6 s ohne Gegenwehr {info['maxLives'] - info['lives']} von {info['maxLives']} Leben verloren, "
              f"{info['stats']['spawned']} Ziele erschienen, Typen: {sorted(seen)}")
        if info['stats']['spawned'] < 5:
            problems.append('Zu wenig los in den ersten 6 s')
        m = await pg.evaluate('__ra.music()')
        print(f"Musik Spiel: Stimmung={m['mood']}, {m['bpm']} BPM (Ziel {m['target']})")
        if m['mood'] != 'game' or m['bpm'] != 110:
            problems.append(f'Spielmusik falsch: {m}')
        await shot(pg, '2_play.png')
        for i in range(10):
            await pg.mouse.move(300 + i * 70, 300 + (i % 3) * 30)
            await pg.mouse.down(); await pg.mouse.up()
            await pg.wait_for_timeout(120)
        await shot(pg, '3_shots.png')
        await pg.keyboard.down('Space'); await pg.wait_for_timeout(800)
        await shot(pg, '4_duck.png')
        await pg.keyboard.up('Space')

        # --- Projektil sichtbar im Flug, dann Ausweichen: 8 s Deckung → kein Treffer, mind. 1x ausgewichen
        for _ in range(200):
            if await pg.evaluate('__ra.bullets()'):
                await shot(pg, '4b_bullet.png'); break
            await pg.wait_for_timeout(25)
        else:
            problems.append('Kein Gegnerprojektil gesehen')
        await pg.wait_for_timeout(400)
        # In Deckung gehen und warten, bis mindestens ein Schuss angekommen ist (max. 15 s)
        before = (await pg.evaluate('__ra.info()'))['stats']
        await pg.keyboard.down('Space')
        for _ in range(150):
            after = (await pg.evaluate('__ra.info()'))['stats']
            if after['dodged'] > before['dodged'] and not await pg.evaluate('__ra.bullets()'):
                break
            await pg.wait_for_timeout(100)
        await pg.keyboard.up('Space')
        print(f"Deckung: {after['damage'] - before['damage']} Treffer, {after['dodged'] - before['dodged']}x ausgewichen")
        if after['damage'] != before['damage']:
            problems.append('Treffer trotz Deckung')
        if after['dodged'] <= before['dodged']:
            problems.append('Kein Ausweichen gezählt (15 s kein Schuss?)')
        if (await pg.evaluate('__ra.info()'))['state'] != 'play':
            problems.append('Runde vorzeitig beendet (zu schwer für den Test?)')

        # --- Pause → Einstellungen: Empfindlichkeit, Musik, Taste N; Werte werden gespeichert
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
        if (await pg.evaluate('__ra.music()'))['mood'] != 'pause':
            problems.append('Musik nicht in Pause-Stimmung')
        await shot(pg, '5_pause.png')
        await pg.click('#openSettingsP'); await pg.wait_for_timeout(200)
        await pg.click('.stab[data-t="mouse"]')
        await pg.fill('#sens', '1.7'); await pg.dispatch_event('#sens', 'input')
        await pg.click('.stab[data-t="audio"]')
        await pg.fill('#mus', '0.35'); await pg.dispatch_event('#mus', 'input')
        await pg.keyboard.press('KeyN'); await pg.wait_for_timeout(600)
        m = await pg.evaluate('__ra.music()')
        if m['on'] or m['running'] or 'aus' not in await pg.inner_text('#musV'):
            problems.append(f'Taste N schaltet Musik nicht aus: {m}')
        await pg.keyboard.press('KeyN'); await pg.wait_for_timeout(200)
        if not (await pg.evaluate('__ra.music()'))['running']:
            problems.append('Taste N schaltet Musik nicht wieder an')
        await shot(pg, '5b_settings.png')
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200)   # zurück zur Pause
        if await pg.locator('#pause').is_hidden():
            problems.append('Esc in Einstellungen führt nicht zurück zur Pause')
        await pg.click('#quit'); await pg.wait_for_timeout(300)
        saved = await pg.evaluate("JSON.parse(localStorage.getItem('reflexArenaMusic')||'{}')")
        if saved.get('vol') != 0.35 or saved.get('on') is not True:
            problems.append(f'Musik-Einstellung nicht gespeichert: {saved}')
        if (await pg.evaluate('__ra.music()'))['mood'] != 'menu':
            problems.append('Musik nach Beenden nicht in Menü-Stimmung')
        if await pg.evaluate("localStorage.getItem('reflexArenaSens')") != '1.7':
            problems.append('Empfindlichkeit nicht gespeichert')

        # --- Einstellungen aus dem Menü: Leistungsmodus speichern, FPS per Taste
        await pg.click('#openSettings'); await pg.click('.stab[data-t="gfx"]')
        await pg.check('#perf')
        saved = await pg.evaluate("JSON.parse(localStorage.getItem('reflexArenaOpts')||'{}')")
        if not saved.get('perf') or not saved.get('raw'):
            problems.append(f'Optionen nicht gespeichert: {saved}')
        await pg.uncheck('#perf')
        await pg.keyboard.press('KeyF'); await pg.wait_for_timeout(1500)   # Text wird alle 0,5 s aktualisiert
        fps = await pg.text_content('#fps')   # HUD ist hinter den Einstellungen ausgeblendet → Textinhalt lesen
        print('FPS-Anzeige:', fps)
        if 'FPS' not in fps or not await pg.is_checked('#fpsOpt'):
            problems.append('FPS-Anzeige fehlt')
        await pg.keyboard.press('KeyF')
        await pg.click('#settingsBack')

        # --- Reaktionstest per Auto-Aim komplett durchspielen
        await pg.click('#openAim'); await pg.click('#startRT')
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
        if (await pg.evaluate('__ra.music()'))['mood'] != 'over':
            problems.append('Musik blendet bei Spielende nicht aus')
        await pg.wait_for_timeout(3200)
        if (await pg.evaluate('__ra.music()'))['running']:
            problems.append('Musik-Scheduler läuft nach dem Ausblenden weiter')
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

        # --- Statistik mit künstlichem Verlauf (25 Reaktionstests mit Lernkurve, 8 Wellenrunden)
        await pg.evaluate("""() => {
          const h=[], t0=Date.now()-25*86400000;
          for(let i=0;i<25;i++){const avg=Math.round(620-i*7+(Math.random()-.5)*80);
            h.push({d:t0+i*86400000,m:'reaction',avg,med:avg-12,best:avg-150,n:30,acc:80,score:9000,wave:0});}
          for(let i=0;i<8;i++)h.push({d:t0+i*3*86400000,m:'waves',avg:700,med:690,best:420,n:20,acc:65,score:4000+i*900,wave:3+(i>>1)});
          localStorage.setItem('reflexArenaHistory',JSON.stringify(h));
        }""")
        await pg.click('#toMenu'); await pg.wait_for_timeout(300)
        await pg.click('#openStats'); await pg.wait_for_timeout(300)
        box = await pg.locator('#chSvg').bounding_box()
        await pg.mouse.move(box['x'] + box['width'] * 0.7, box['y'] + box['height'] / 2)
        await pg.wait_for_timeout(200)
        if await pg.locator('#tip').is_hidden():
            problems.append('Tooltip im Diagramm erscheint nicht')
        await shot(pg, '8_stats_reaction.png')
        dots = await pg.locator('#chSvg circle[fill="#35e0ff"]').count()
        if dots != 25:
            problems.append(f'Diagramm: {dots} statt 25 Punkte')
        await pg.click('.tab[data-m="waves"]'); await pg.wait_for_timeout(200)
        await shot(pg, '9_stats_waves.png')
        await pg.click('#stReset'); await pg.click('#stReset'); await pg.wait_for_timeout(200)
        if await pg.evaluate("localStorage.getItem('reflexArenaHistory')"):
            problems.append('Verlauf löschen funktioniert nicht')
        await pg.set_viewport_size({'width': 390, 'height': 800}); await pg.wait_for_timeout(300)
        await shot(pg, '10_stats_narrow.png')
        await pg.keyboard.press('Escape')

        print('Fehler:', errs or 'keine')
        await b.close()
    problems += errs
    if problems:
        print('PROBLEME:', problems); sys.exit(1)
    print('OK')

asyncio.run(main())
