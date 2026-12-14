# Ansager-Aufnahmen

Hier kommen die eigenen Sprachaufnahmen hin. Fehlende Dateien spricht automatisch die Browser-Stimme –
du kannst also nach und nach aufnehmen.

## So geht's

1. Datei mit dem **Dateinamen aus der Tabelle** hier ablegen, z. B. `double.mp3`.
2. **Varianten** (werden zufällig abgewechselt): `waveclear.mp3`, `waveclear_2.mp3`, `waveclear_3.mp3` …
3. Im Projektordner einmal ausführen: `python3 tools/ann_manifest.py`
   → schreibt `audio/ann/manifest.js` (Liste der vorhandenen Dateien) und warnt bei unbekannten Namen.
4. Committen/pushen – fertig. (Oder einfach Claude Bescheid sagen.)

## Aktuelle Aufnahmen: Kokoro TTS (generiert)

Alle Dateien hier sind mit **Kokoro TTS** erzeugt (`tools/ann_voice.py`). Eigene Aufnahmen ersetzen sie einfach:
Datei gleichen Namens überschreiben und `python3 tools/ann_manifest.py` ausführen.

- **Aktiv:** Stimme `af_bella`, Tempo 1.0, Effekt-Preset `arena` – für beide Rollen (`hype` und `system`).
  Rollen, Stimmen, Tempo und Presets stehen als Konstanten oben in `tools/ann_voice.py`
  (`ROLES`, `PRESETS`; `system`-Rolle = Kategorie `warn`, `systemsonline` und `newenemy*`).
- **arena:** −1,5 Halbtöne, Hochpass 100 Hz, Präsenz +4 dB bei 4 kHz, Kompressor 6:1, leichter Chorus, kurzer Hall.
  **system** (Reserve): −1 Halbton, Funk-EQ 280 Hz–4,2 kHz, Flanger + Chorus, wenig Hall.
  Danach Stille abschneiden und Lautheit auf −14 LUFS / −1,5 dBTP.
- **Neu erzeugen** (Setup einmalig: `brew install python@3.12 ffmpeg espeak-ng`,
  `python3.12 -m venv .venv-voice && .venv-voice/bin/pip install kokoro soundfile`):
  ```
  .venv-voice/bin/python tools/ann_voice.py                         # nur fehlende Dateien
  .venv-voice/bin/python tools/ann_voice.py --force                 # alles neu
  .venv-voice/bin/python tools/ann_voice.py --only double,engage --force
  .venv-voice/bin/python tools/ann_voice.py --role system --force
  ```
  Die Texte kommen aus `EV` in `index.html`; neue Ansagen dort eintragen und das Skript erneut ausführen.
- **Lizenz:** Kokoro-82M von hexgrad (https://huggingface.co/hexgrad/Kokoro-82M), Apache-2.0-Lizenz –
  die erzeugten Audiodateien dürfen frei (auch kommerziell) genutzt werden.

**Format:** MP3 (oder OGG/WAV/M4A), mono, 44,1 kHz, Stille am Anfang/Ende abschneiden, Lautstärke normalisieren,
möglichst kurz (Hype-Ansagen < 1 s, Ablauf/Warnungen < 1,5 s). Englisch, Stil: Arena-Ansager, Warnungen eher
sachliche Systemstimme.

**Zahlen für „Wave 3“:** `wave.mp3` („Wave“) plus `n1.mp3` … `n5.mp3` (Welle im Sektor; `n6`–`n50` sind Reserve). Das Spiel setzt
„Wave“ + Zahl + „Engage“ zusammen.

**Priorität** (bei gleichzeitigen Ereignissen gewinnt die höhere, mind. 1,5 s Abstand): Warnung 6 > Ablauf 5 >
Multikill 4 > Reaktion 3 > Combo 2 > Krit 1.

| Datei (Key) | Text | Kategorie | Wann | Varianten-Tipp |
|---|---|---|---|---|
| `sharp` | Sharp | Combo (2) | Combo 10 |  |
| `precise` | Precise | Combo (2) | Combo 20 |  |
| `deadly` | Deadly | Combo (2) | Combo 30 |  |
| `flawless` | Flawless | Combo (2) | Combo 50 |  |
| `untouchable` | Untouchable | Combo (2) | Combo 75 |  |
| `perfection` | Perfection | Combo (2) | Combo 100 |  |
| `combo_lost` | Combo lost | Combo (2) | Combo ab 20 reißt |  |
| `headhunter` | Headhunter | Krit (1) | 3 Krits in Folge |  |
| `sniper` | Sniper | Krit (1) | 5 Krits in Folge |  |
| `deadeye` | Dead eye | Krit (1) | 8 Krits in Folge |  |
| `precision` | Precision build | Krit (1) | Set-Bonus Precision Build |  |
| `adrenaline` | Adrenaline build | Krit (1) | Set-Bonus Adrenaline (3 Tempo-Karten) | |
| `bastion` | Bastion build | Krit (1) | Set-Bonus Bastion (3 Verteidigungs-Karten) | |
| `breach` | Breach build | Krit (1) | Set-Bonus Breach (3 Durchschlags-/Explosions-Karten) | |
| `double` | Double kill | Multikill (4) | 2 Kills ≤ 1,2 s | 2–3 |
| `triple` | Triple kill | Multikill (4) | 3 Kills |  |
| `quad` | Quad kill | Multikill (4) | 4 Kills |  |
| `rampage` | Rampage | Multikill (4) | 5+ Kills |  |
| `lightning` | Lightning | Reaktion (3) | Kill < 300 ms |  |
| `reflexmaster` | Reflex master | Reaktion (3) | 3 Kills < 400 ms in Folge |  |
| `justintime` | Just in time | Reaktion (3) | Kill kurz vor gegnerischem Schuss |  |
| `deflected` | Deflected | Reaktion (3) | Kugel zurückgeworfen (Karte Deflect) |  |
| `systemsonline` | Systems online | Ablauf (5) | Spielstart |  |
| `countdown_3` | Three | Ablauf (5) | Countdown |  |
| `countdown_2` | Two | Ablauf (5) | Countdown |  |
| `countdown_1` | One | Ablauf (5) | Countdown |  |
| `engage` | Engage | Ablauf (5) | nach Countdown / Wellenstart |  |
| `wave` | Wave | Ablauf (5) | „Wave“ + Zahl (n7) |  |
| `lastone` | Last one | Ablauf (3) | letzter Gegner der Welle | 2–3 |
| `waveclear` | Wave survived | Ablauf (5) | Welle geschafft (mit Treffer) | |
| `perfectwave` | Perfect wave | Ablauf (5) | Welle ohne Treffer |  |
| `sectorclear` | Sector cleared, Sector clean | Ablauf (5) | Sektor geschafft (nach Welle 5 jedes Sektors) | 2 |
| `newsector` | New sector | Ablauf (5) | (Reserve) |  |
| `boss_warning` | Warning. Boss incoming | Ablauf (5) | Boss erscheint (Alarm läuft parallel) |  |
| `enginedown` | Engine down, Engine destroyed | Ablauf (3) | Hive: Triebwerk zerstört | 2 |
| `coreexposed` | Core exposed | Ablauf (5) | Hive: alle Triebwerke zerstört | |
| `bossdown` | Boss down | Ablauf (5) | Boss besiegt |  |
| `phase2` | Phase two | Ablauf (5) | Boss Phase 2 |  |
| `phase3` | Phase three | Ablauf (5) | Boss Phase 3 |  |
| `newenemy` | New enemy detected | Ablauf (5) | neuer Gegnertyp (allgemein) |  |
| `newenemy_armored` | Armored units detected | Ablauf (5) | erster gepanzerter Roboter |  |
| `newenemy_shieldbot` | Shield units detected | Ablauf (5) | erster Schild-Roboter |  |
| `newenemy_kamikaze` | Kamikaze drones incoming | Ablauf (5) | erste Kamikaze-Drohne |  |
| `newenemy_friendly` | Friendly units in the area. Hold your fire | Ablauf (5) | erste grüne Drohne |  |
| `newenemy_peeker` | Scouts in cover | Ablauf (5) | erster Späher |  |
| `newenemy_armoredDrone` | Armored drones detected | Ablauf (5) | erste gepanzerte Drohne |  |
| `newenemy_pyro` | Flamethrower units detected | Ablauf (5) | erster Flammenwerfer-Bot | |
| `newenemy_tesla` | Tesla coil detected. Take cover | Ablauf (5) | erste Tesla-Spule | |
| `critical` | Critical damage | Warnung (6) | nur noch 1 Herz |  |
| `friendlyfire` | Friendly fire | Warnung (6) | grüne Drohne getroffen |  |
| `liferestored` | Life restored | Warnung (6) | Herz zurück | 2–3 |
| `secondchance` | Second chance | Warnung (6) | Zweite Chance ausgelöst |  |
| `newrecord` | New record | Ablauf (5) | neuer Rekord |  |
| `missionfailed` | Mission failed, Game over | Ablauf (5) | Game Over | 2–3 |
| `n1` … `n50` | 1 … 50 | Ablauf (5) | Zahl nach „Wave“ | |
