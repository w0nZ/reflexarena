# Reflex Arena – Projektkontext für Claude Code

## Ziel
Arcade-Aim-Trainer im Stil klassischer Lightgun-Shooter (Time Crisis, Virtua Cop).
Trainiert **Reaktionszeit** und **Hand-Auge-Koordination**, soll dabei Spaß machen.
Der Spieler bewegt sich nicht, kann aber in Deckung gehen.

- Zielplattformen: **Mac und Windows** (Browser). Smartphone vorerst nicht vorgesehen,
  weil Touch-Zielen nicht auf Maus-Aim übertragbar ist.
- Kommunikation mit Fabian: Deutsch, direkt und knapp.
- Arbeitsweise: **git** nutzen, kleine, sinnvolle Commits mit deutschen Commit-Messages.
- **Versionierung:** Bei jeder Spieländerung `VERSION`/`VERSION_DATE` in `index.html` erhöhen
  (Feature = Minor, Fix = Patch), Eintrag in `CHANGELOG.md`, Git-Tag `vX.Y.Z` setzen.

## Stand (12.12.2026)
Spielbarer Prototyp, headless getestet (Playwright + Chrome/SwiftShader): keine JS-Fehler,
Gegner, Deckung, Nachladen, Warnanzeige und Game-Over-Auswertung funktionieren.
**Noch nicht mit echter Maus getestet** → Spielgefühl und Schwierigkeit brauchen Feintuning.

Git-Historie: Die ursprünglichen Commits gingen verloren, das Repo wurde am 12.12.2026 neu
angelegt (erster Commit = Prototyp-Stand). Seitdem dazugekommen:
- Three.js lokal in `vendor/` (CDN nur noch Fallback) → läuft offline
- Welle 1–2 entschärft, max. gleichzeitig aufladende Gegner begrenzt
- Empfindlichkeitsregler auch im Pause-Menü
- **Reaktionstest-Modus** (60 s) und Rundenverlauf in `localStorage`
- Zielgefühl: Szene steht beim Zielen still, Optionen „Rohe Mausdaten“/„Leistungsmodus“, FPS-Anzeige (F)
- **Statistik-Bildschirm** (Menü → Statistik): Kacheln, SVG-Verlaufsdiagramm mit gleitendem Ø (5), Tabelle
- Faires Ausweichen: sichtbare Projektile, frühe Warnung, Lade-Ton, „AUSGEWICHEN!“
- Versionsanzeige + Update-Check/Auto-Reload (aktuell **v0.6.0**, Details in `CHANGELOG.md`)

## Hosting / GitHub
- Repo: https://github.com/w0nZ/reflexarena (öffentlich), Branch `main`
- GitHub Pages aus `main` / Root: https://w0nz.github.io/reflexarena/ (`.nojekyll` vorhanden)
- Pages cached ca. 10 min → der eingebaute Update-Check lädt neue Versionen im Menü automatisch
- Commits mit noreply-Adresse (repo-lokale git-Config), keine private E-Mail verwenden
- Nach jedem Versions-Commit: `git push && git push --tags`

## Dateien
- `index.html` – das komplette Spiel (HTML, CSS, JS in einer Datei, ~800 Zeilen)
- `vendor/three.min.js` – Three.js r128 (lokale Kopie)
- `README.md` – Kurzbeschreibung, Steuerung, Teststart
- `CHANGELOG.md` – Versionen
- `tests/update_test.py` – Update-Check über lokalen HTTP-Server (neue Version simuliert)
- `tests/smoke_test.py` – Menü, Wellen, Pause, Reaktionstest per Auto-Aim; CDN geblockt; Screenshots in `tests/shots/`
- `.gitignore` – ignoriert `node_modules/`, `tests/shots/`, `.DS_Store`

## Technik
- **Three.js r128** aus `vendor/`, Fallback CDN (`cdnjs.cloudflare.com`), kein Build-Schritt
- Schriften: Russo One + Inter (Google Fonts)
- Sound: komplett per WebAudio synthetisiert (keine Audiodateien)
- Maus: Pointer Lock, standardmäßig mit `unadjustedMovement` (rohe Mausdaten, Option `raw`);
  Fallback auf normalen Cursor, falls Pointer Lock verweigert wird
- Zielen im Lightgun-Stil: virtueller Cursor bewegt sich über den Bildschirm, **die Kamera folgt
  bewusst nicht** (früheres Mitdrehen/Wippen ließ Ziele unter dem Cursor wandern → wirkte schwammig;
  Auto-Aim-Trefferquote im Test stieg nach dem Entfernen von 82 % auf 100 %).
  Kamerabewegung nur bei Ereignissen: Rückstoß-Ruck (`recoil`, ~80 ms, erst nach der Trefferprüfung),
  Wackeln bei Kills (`shake` 0,12) und eigenen Treffern (0,35)
- Fadenkreuz wird direkt im `mousemove` gesetzt (`placeCross`), unabhängig von der 3D-Bildrate
- Optionen `reflexArenaOpts` = `{raw, perf}`; `perf` setzt Pixelratio 1 statt bis zu 2
- Taste F: FPS + langsamster Frame im 0,5-s-Fenster + Pixelratio
- `localStorage`: `reflexArenaBest` (`score`, `rt` = beste Ø Wellen, `rtTest` = Rekord Reaktionstest),
  `reflexArenaSens`, `reflexArenaHistory` (Array, max. 300 Runden:
  `{d, m:'waves'|'reaction', avg, med, best, n, acc, score, wave}`)
- Update-Check: nur über http(s). Lädt `index.html?nocache=…` mit `cache:'no-store'`, liest `VERSION` per Regex.
  Neue Version → im Menü `location.replace(...?v=<neu>)`, in Pause/Ergebnis Hinweis `#upd`, im Spiel nichts.
  Prüft 3 s nach Start, jede Minute und bei Tab-Rückkehr.
- Test-Hook: `index.html?test` setzt `window.__ra` (`info()`, `targets()` mit Bildschirmkoordinaten)

### Code-Aufbau in `index.html` (Abschnitte im Script)
Renderer/Szene → Audio (`sfx`) → Zustand + Schwierigkeit (`D`) → Gegner (spawn/build) →
Effekte (Partikel, Tracer, schwebender Text) → HUD → Schießen/Treffer → Gegner-Update →
Wellen → Kamera/Loop → Ablauf (Start, Pause, Game Over, Statistik-Bildschirm) → Eingaben

### Statistik-Bildschirm
Tabs Reaktionstest/Wellen (`stMode`), Kennzahl je Modus in `METRIC` (Reaktion: Ø ms, niedriger besser;
Wellen: Punkte, Achse ab 0). Diagramm handgebaut als SVG (`drawChart`): Punkte = Runden (Cyan),
Linie = gleitender Ø über 5 Runden (Gold), Bestwert beschriftet, Hover-Fadenlinie + Tooltip, max. 100 Runden.
Tabelle: letzte 15 Runden. „Verlauf löschen“ in zwei Klicks (kein `confirm()`, blockiert sonst Tests).

## Modi
- `mode='waves'`: Wellenmodus (unten beschrieben)
- `mode='reaction'`: 60 s (`RT_DUR`), immer genau ein Roboter, nach dessen Ende zufällige Pause
  0,6–1,8 s. Ziel steigt in 0,08 s auf, Messung ab 30 ms nach Spawn, steht `RT_LIFE`=1,5 s,
  danach „verpasst“. Kein Gegenfeuer, keine Deckung, unendlich Munition.
  Auswertung: Ø, Median, Beste, σ, Treffer, Verpasst, Trefferquote; Rekord ab 10 Treffern.

## Gameplay (Wellen)
- **Steuerung:** Maus zielen, Linksklick schießen, Rechtsklick/Leertaste halten = Deckung
  (lädt nach 0,28 s auf 8 Schuss nach), Esc/P Pause, M Ton, F FPS-Anzeige
- **Leben:** 5. Treffer machen 0,8 s unverwundbar.
- **Roboter:** tauchen hinter 9 Kisten auf, warten kurz, laden einen roten Schuss auf
  (Auge blinkt, Kugel wächst), feuern max. 2× und verschwinden dann.
  Kopftreffer = doppelter Schaden. Ab Welle 4 gepanzerte Roboter (2 HP).
- **Drohnen:** fliegen zu zufälligen Wegpunkten, laden auf (Licht blinkt rot), feuern max. 3×.
  Ab Welle 6 teils 2 HP.
- **Grüne Drohnen** (ab Welle 2): nicht schießen → kostet ein Leben und 250 Punkte.
- **Goldene Kristalle:** schnell, +300 Punkte und +1 Leben.
- **Gegnerschuss:** sichtbares Projektil (`fireBullet`, fx-Typ `'b'`), fliegt `D.bulletT()` auf die
  stehende Kopfhöhe. Treffer wird erst bei Ankunft entschieden: `duckT>0.55` → „AUSGEWICHEN!“
  (`stats.dodged`), sonst `playerHit`. Projektile frieren in der Pause ein, werden bei Spielende entfernt.
- **Warnung:** roter Bildschirmrand ab Ladebeginn (Stärke ~ charge², Pulsfrequenz steigt), voll solange
  ein Projektil fliegt; nur sichtbar, wenn man nicht in Deckung ist.
- **Lade-Ton** (`chargeTone`): steigt 320→1400 Hz über die Aufladezeit, Stereo-Pan nach Bildschirm-x;
  wird bei Tod/Entfernen gestoppt, Pause suspendiert den AudioContext.
- Gemessen (Welle 1, headless): Ducken 300 ms nach Ladebeginn → 0 Treffer; 150 ms nach Abschuss → 0;
  280 ms nach Abschuss → zu spät.
- **Punkte:** Roboter 100 (+50 Kopf, +100 unter 400 ms, +50 unter 700 ms), Drohne 150/220,
  Combo-Multiplikator bis x2,5 (alle 5 Treffer +0,5). Fehlschuss setzt die Combo zurück.
  Wellenbonus 200 × Welle, verdoppelt ohne kassierten Treffer.
- **Reaktionszeit** wird bei Robotern gemessen: vom Auftauchen bis zum Abschuss,
  nach jedem Kill als „xxx ms“ am Fadenkreuz angezeigt.
- **Auswertung am Ende:** Punkte, Welle, Ø/beste Reaktion, Trefferquote,
  „vor dem Schuss erledigt“, Kopftreffer, Max. Combo, Ausgewichen, grüne Treffer.

### Schwierigkeit (Objekt `D`, abhängig von `wave`)
| Parameter | Formel |
|---|---|
| Aufladezeit bis Schuss | `max(0.45, 1.6 - (wave-1)*0.13)` s (Drohnen ×1,15) |
| Projektil-Flugzeit | `max(0.22, 0.3 - (wave-1)*0.01)` s |
| Wartezeit vor dem Aufladen | `rand(0.35,0.8) * max(0.35, 1-(wave-1)*0.09)` s |
| Gegner pro Welle | `6 + wave*3` |
| Max. gleichzeitig | `min(7, ceil(wave*0.75))` |
| Max. gleichzeitig aufladend | Welle 1–2: 1, 3–5: 2, danach unbegrenzt |
| Spawn-Intervall | `max(0.3, 1.7 - (wave-1)*0.15)` s |
| Drohnen-Anteil | `min(0.5, 0.15 + wave*0.05)` |
| Drohnen-Tempo | `2.2 + wave*0.45` |
| Panzer-Anteil | ab Welle 4: `min(0.4, (wave-3)*0.1)` |

## Bekannte Punkte / offen
- Schwierigkeit und Empfindlichkeit mit echter Maus abstimmen (Welle 1 entschärft:
  ohne Gegenwehr jetzt 1 statt 2 Leben in 6 s verloren).
- Dauer-Deckung ist ohne Nachteil: Roboter verschwinden nach 2 Schüssen, Wellen lassen sich „aussitzen“
  → ggf. Strafe für entkommene Gegner oder Zeitlimit pro Welle.
- Bewertungsstufen (`ratingFor`) gelten für beide Modi; für den Reaktionstest evtl. eigene Stufen.
- Waffenmodell ist sehr simpel (Boxen), Gegner ebenfalls Low-Poly.
- Robotermodell skaliert per `RS=1.25`, Versteck-Tiefe `HID=2.8`.

## Ideen für nächste Schritte
1. Empfindlichkeit eher als „Pixel pro cm Mausweg“ statt cm/360° (Lightgun-Cursor, keine Kameradrehung)
2. Bossgegner alle 5 Wellen, mehr Gegnertypen (z. B. Schild-Roboter, Kamikaze-Drohnen)
3. Bessere Modelle/Effekte, Treffer-Feedback, Musik
4. Desktop-App-Version (z. B. Tauri/Electron) oder Port nach Godot, falls es ein „echtes“ Spiel werden soll

## Testen
```
pip install playwright && playwright install chromium
python3 tests/smoke_test.py
python3 tests/update_test.py
```
Manuell: `index.html` im Browser öffnen (unter macOS: `open index.html`).
