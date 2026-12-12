# Reflex Arena – Projektkontext für Claude Code

## Ziel
Arcade-Aim-Trainer im Stil klassischer Lightgun-Shooter (Time Crisis, Virtua Cop).
Trainiert **Reaktionszeit** und **Hand-Auge-Koordination**, soll dabei Spaß machen.
Der Spieler bewegt sich nicht, kann aber in Deckung gehen.

- Zielplattformen: **Mac und Windows** (Browser). Smartphone vorerst nicht vorgesehen,
  weil Touch-Zielen nicht auf Maus-Aim übertragbar ist.
- Kommunikation mit Fabian: Deutsch, direkt und knapp.
- Arbeitsweise: **git** nutzen, kleine, sinnvolle Commits mit deutschen Commit-Messages.

## Stand (12.12.2026)
Spielbarer Prototyp, headless getestet (Playwright + Chrome/SwiftShader): keine JS-Fehler,
Gegner, Deckung, Nachladen, Warnanzeige und Game-Over-Auswertung funktionieren.
**Noch nicht mit echter Maus getestet** → Spielgefühl und Schwierigkeit brauchen Feintuning.

Commits bisher:
1. Erster spielbarer Prototyp
2. README und Playwright-Smoke-Test
3. Diese Datei (CLAUDE.md)

## Dateien
- `index.html` – das komplette Spiel (HTML, CSS, JS in einer Datei, ~700 Zeilen)
- `README.md` – Kurzbeschreibung, Steuerung, Teststart
- `tests/smoke_test.py` – spielt das Spiel headless an, speichert Screenshots in `tests/shots/`
- `.gitignore` – ignoriert `node_modules/`, `tests/shots/`, `.DS_Store`

## Technik
- **Three.js r128** vom CDN (`cdnjs.cloudflare.com`), kein Build-Schritt
- Schriften: Russo One + Inter (Google Fonts)
- Sound: komplett per WebAudio synthetisiert (keine Audiodateien)
- Maus: Pointer Lock mit `unadjustedMovement` (rohe Mausdaten); Fallback auf normalen Cursor,
  falls Pointer Lock verweigert wird
- Zielen im Lightgun-Stil: virtueller Cursor bewegt sich über den Bildschirm,
  Kamera folgt nur leicht (Parallaxe)
- Highscore, beste Ø-Reaktionszeit und Empfindlichkeit in `localStorage`
  (Keys: `reflexArenaBest`, `reflexArenaSens`)

### Code-Aufbau in `index.html` (Abschnitte im Script)
Renderer/Szene → Audio (`sfx`) → Zustand + Schwierigkeit (`D`) → Gegner (spawn/build) →
Effekte (Partikel, Tracer, schwebender Text) → HUD → Schießen/Treffer → Gegner-Update →
Wellen → Kamera/Loop → Ablauf (Start, Pause, Game Over) → Eingaben

## Gameplay
- **Steuerung:** Maus zielen, Linksklick schießen, Rechtsklick/Leertaste halten = Deckung
  (lädt nach 0,28 s auf 8 Schuss nach), Esc/P Pause, M Ton
- **Leben:** 5. Treffer machen 0,8 s unverwundbar.
- **Roboter:** tauchen hinter 9 Kisten auf, warten kurz, laden einen roten Schuss auf
  (Auge blinkt, Kugel wächst), feuern max. 2× und verschwinden dann.
  Kopftreffer = doppelter Schaden. Ab Welle 4 gepanzerte Roboter (2 HP).
- **Drohnen:** fliegen zu zufälligen Wegpunkten, laden auf (Licht blinkt rot), feuern max. 3×.
  Ab Welle 6 teils 2 HP.
- **Grüne Drohnen** (ab Welle 2): nicht schießen → kostet ein Leben und 250 Punkte.
- **Goldene Kristalle:** schnell, +300 Punkte und +1 Leben.
- **Warnung:** roter Bildschirmrand, wenn ein Gegner kurz vorm Schuss ist und man nicht in Deckung ist.
- **Punkte:** Roboter 100 (+50 Kopf, +100 unter 400 ms, +50 unter 700 ms), Drohne 150/220,
  Combo-Multiplikator bis x2,5 (alle 5 Treffer +0,5). Fehlschuss setzt die Combo zurück.
  Wellenbonus 200 × Welle, verdoppelt ohne kassierten Treffer.
- **Reaktionszeit** wird bei Robotern gemessen: vom Auftauchen bis zum Abschuss,
  nach jedem Kill als „xxx ms“ am Fadenkreuz angezeigt.
- **Auswertung am Ende:** Punkte, Welle, Ø/beste Reaktion, Trefferquote,
  „vor dem Schuss erledigt“, Kopftreffer, Max. Combo, grüne Treffer.

### Schwierigkeit (Objekt `D`, abhängig von `wave`)
| Parameter | Formel |
|---|---|
| Aufladezeit bis Schuss | `max(0.42, 1.5 - (wave-1)*0.12)` s |
| Gegner pro Welle | `6 + wave*3` |
| Max. gleichzeitig | `min(7, 1 + ceil(wave*0.7))` |
| Spawn-Intervall | `max(0.3, 1.7 - (wave-1)*0.15)` s |
| Drohnen-Anteil | `min(0.5, 0.15 + wave*0.05)` |
| Drohnen-Tempo | `2.2 + wave*0.45` |
| Panzer-Anteil | ab Welle 4: `min(0.4, (wave-3)*0.1)` |

## Bekannte Punkte / offen
- Schwierigkeit und Empfindlichkeit mit echter Maus abstimmen (Welle 1 evtl. zu hart:
  im Test gingen ohne Gegenwehr in ~6 s 2 Leben verloren).
- Waffenmodell ist sehr simpel (Boxen), Gegner ebenfalls Low-Poly.
- Ohne Internet startet das Spiel nicht (Three.js vom CDN) → ggf. lokal einbinden.
- Robotermodell skaliert per `RS=1.25`, Versteck-Tiefe `HID=2.8`.

## Ideen für nächste Schritte
1. **Modi:** 60-Sekunden-Reaktionstest (nur Pop-up-Ziele, saubere Messung) neben dem Wellenmodus
2. **Fortschritt:** Verlauf der Ø-Reaktionszeit über mehrere Sessions (Diagramm)
3. **Empfindlichkeit in cm/360°** passend zu anderen Shootern einstellbar
4. Bossgegner alle 5 Wellen, mehr Gegnertypen (z. B. Schild-Roboter, Kamikaze-Drohnen)
5. Bessere Modelle/Effekte, Treffer-Feedback, Musik
6. Desktop-App-Version (z. B. Tauri/Electron) oder Port nach Godot, falls es ein „echtes“ Spiel werden soll

## Testen
```
pip install playwright && playwright install chromium
python3 tests/smoke_test.py
```
Optional `npm i three@0.128.0` im Projektordner: Der Test nutzt dann die lokale Kopie statt des CDN.
Manuell: `index.html` im Browser öffnen (unter macOS: `open index.html`).
