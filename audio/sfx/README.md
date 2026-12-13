# Sound-Samples (Sound 2.0, ab v0.22)

Alle Samples sind **CC0** (gemeinfrei, auch kommerziell frei nutzbar, keine Namensnennung nötig) und stammen von OpenGameArt:

| Paket | Urheber | Link |
|---|---|---|
| 50 CC0 Sci-Fi SFX | rubberduck | https://opengameart.org/content/50-cc0-sci-fi-sfx |
| 100 CC0 SFX | rubberduck | https://opengameart.org/content/100-cc0-sfx |
| 100 CC0 SFX #2 | rubberduck | https://opengameart.org/content/100-cc0-sfx-2 |
| 75 CC0 breaking/falling/hit SFX | rubberduck | https://opengameart.org/content/75-cc0-breaking-falling-hit-sfx |
| 25 CC0 bang/firework SFX | rubberduck | https://opengameart.org/content/25-cc0-bang-firework-sfx |
| 63 Digital Sound Effects | Kenney (kenney.nl) | https://opengameart.org/content/63-digital-sound-effects-lasers-phasers-space-etc |

Nur CC0-Pakete verwendet (CC-BY/CC-BY-SA bewusst nicht, um Lizenzauflagen zu vermeiden).

## Dateien
- `<name>_<n>.mp3` – bearbeitete Samples (mono, 44,1 kHz, Stille abgeschnitten, gekürzt, Spitze −1 dBFS). Mehrere
  Nummern = Varianten, das Spiel wählt zufällig. Diese Dateien sind die Quelle – auch für einen späteren Godot-Port.
- `bank.js` – alle MP3s base64-kodiert (`window.SFX_BANK`), wird per `<script>` geladen (funktioniert auch unter `file://`).
  **Nicht von Hand bearbeiten.**

| Name | Einsatz |
|---|---|
| gun | Schuss der Spielerwaffe (+ Sub-Punch aus Synthese) |
| click | leeres Magazin |
| magout / magin | Nachladen Anfang / Ende |
| hit, clang | Treffer am Gegner, Panzer/Schild |
| boom, explosion | Kill, große Explosion (Kamikaze, Triebwerk, Boss, Karten-Explosionen) |
| laser / laserhi / laserheavy | Gegnerschuss Roboter / Drohne / Hive-Kern |
| bullet | Kugelfeuer (Bulwark-Salven) |
| plasma | langsame Kugel (Hive) |
| zap | Blitz (Chain Lightning, später Tesla) |
| hurt, glass | eigener Treffer, Combo verloren |

## Austauschen / neu bauen
- Eine Datei ersetzen (gleicher Name) → `python3 tools/sfx_build.py` baut `bank.js` neu.
- Neue Variante: weitere Nummer anlegen (z. B. `gun_4.mp3`) → Bank neu bauen.
- Komplette Auswahl neu importieren: Rohpakete entpacken, `python3 tools/sfx_build.py --src <ordner>`
  (Zuordnung in `SOURCES` oben im Skript).
- Testmodus (`?dev`): im Menü unter „Sound-Test“ jeden Effekt einzeln anhören.
