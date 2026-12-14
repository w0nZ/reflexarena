"""Test für Versionsanzeige und Auto-Reload bei neuer Version.

Startet einen lokalen HTTP-Server (der Update-Check ist unter file:// absichtlich aus),
liefert dann eine index.html mit höherer VERSION aus und prüft:
- im Menü wird automatisch mit ?v=<neu> neu geladen, ohne Endlosschleife
- auf dem Ergebnisbildschirm erscheint nur ein Hinweis
"""
import asyncio, functools, http.server, pathlib, re, sys, threading
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
HTML = (ROOT / 'index.html').read_text(encoding='utf-8')
CUR = re.search(r"const VERSION='([0-9.]+)'", HTML).group(1)
NEW = CUR + '.99'
NEW_HTML = HTML.replace(f"const VERSION='{CUR}'", f"const VERSION='{NEW}'", 1)


def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    h = functools.partial(Quiet, directory=str(ROOT))
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


async def main():
    srv = serve(); base = f'http://127.0.0.1:{srv.server_port}/index.html'
    problems, loads = [], []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        pg = await b.new_page(viewport={'width': 1280, 'height': 720})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('framenavigated', lambda f: loads.append(f.url) if f == pg.main_frame else None)
        await pg.goto(base + '?test'); await pg.wait_for_timeout(800)
        ver = await pg.inner_text('#ver')
        print('Versionsanzeige:', ver)
        if CUR not in ver:
            problems.append('Version nicht angezeigt')

        # Ab jetzt liefert der "Server" eine neuere Version
        await pg.route('**/index.html*', lambda r: r.fulfill(body=NEW_HTML, content_type='text/html'))

        # 1) Ergebnisbildschirm: nur Hinweis, kein Reload
        await pg.click('#openAim'); await pg.click('#startRT'); await pg.wait_for_timeout(300)
        await pg.evaluate('__ra.checkUpdate()'); await pg.wait_for_timeout(300)
        if not await pg.locator('#upd').is_hidden():
            problems.append('Hinweis erscheint mitten im Spiel')
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)   # Pause
        await pg.evaluate('__ra.checkUpdate()'); await pg.wait_for_timeout(300)
        if await pg.locator('#upd').is_hidden():
            problems.append('Kein Update-Hinweis in der Pause')
        else:
            print('Hinweis in der Pause:', await pg.inner_text('#updT'))
        n_before = len(loads)

        # 2) Zurück ins Menü → automatischer Reload mit ?v=NEU
        await pg.click('#quit'); await pg.wait_for_timeout(2500)
        print('Navigationen:', loads)
        if not any(f'v={NEW}' in u for u in loads[n_before:]):
            problems.append('Kein Reload mit neuer Version')
        info = await pg.evaluate('__ra.info()')
        if info['version'] != NEW:
            problems.append(f"Nach Reload Version {info['version']} statt {NEW}")
        # 3) Keine Endlosschleife: weiterer Check darf nicht erneut laden
        n = len(loads)
        await pg.evaluate('__ra.checkUpdate()'); await pg.wait_for_timeout(1500)
        if len(loads) != n:
            problems.append('Reload-Schleife')
        await b.close()
    srv.shutdown()
    problems += errs
    if problems:
        print('PROBLEME:', problems); sys.exit(1)
    print('OK')

asyncio.run(main())
