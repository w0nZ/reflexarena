# Reflex Arena

Arcade-Aim-Trainer im Stil klassischer Lightgun-Shooter (Time Crisis / Virtua Cop).
Fokus: Reaktionszeit und Hand-Auge-Koordination.

## Sprache
Das Spiel ist komplett auf Englisch (seit v0.32). Diese Doku bleibt deutsch.

## Starten

**Online spielen:** https://w0nz.github.io/reflexarena-prototype/

Lokal: `index.html` im Browser öffnen (Chrome, Edge, Firefox, Safari). Läuft auf Mac und Windows,
keine Installation nötig. Three.js liegt in `vendor/`, das Spiel läuft also auch offline
(Fonts fallen ohne Internet auf Systemschriften zurück).

## Modi

- **Wellen:** Arcade-Modus mit Deckung, Gegenfeuer und steigendem Tempo
- **Reaktionstest:** 60 Sekunden, je ein Pop-up-Ziel mit zufälliger Wartezeit, kein Gegenfeuer.
  Auswertung: Ø, Median, beste Zeit, Streuung (σ), Treffer, Verpasst, Trefferquote

## Handbuch

Im Menü unter **Handbuch**: Anleitung, alle Gegner, Bosse und Sonderziele (Werte, Schwachstellen, Tipps) sowie
alle Waffen und Granaten mit Werten, Stärken und Schwächen. Neue Gegner-Einträge erscheinen erst, wenn man den Gegner besiegt (bzw. das Sonderziel gesehen) hat.

## Testmodus

`index.html?dev` (online: https://w0nz.github.io/reflexarena-prototype/?dev) startet einen Testmodus mit eigenem Spielstand:
unendlich Chips, alle Karten frei, Startwelle wählbar, unverwundbar, Karten geben, Gegner spawnen, Welle
überspringen (Taste K). Nichts davon wird gewertet oder verändert den normalen Fortschritt.

## Version und Updates

Die Version steht unten im Menü (Änderungen: `CHANGELOG.md`). Gehostet prüft das Spiel jede Minute,
ob eine neuere Version online ist, und lädt sie im Menü automatisch neu (nie mitten in einer Runde).
Lokal per `file://` ist das abgeschaltet und auch nicht nötig.

## Statistik

Im Menü unter **Statistik**: Verlauf aller Runden (lokal im Browser gespeichert) mit Diagramm,
gleitendem Durchschnitt und Trend, getrennt nach Modus.

## Steuerung

Alle Tasten sind unter **Einstellungen › Steuerung** frei belegbar (auch Maustasten und Mausrad). Standard:


- Maus: zielen · Linksklick: schießen
- **S** halten (oder Leertaste): Deckung
- **A / D**: eine Position nach links / rechts (5 Positionen) – Gegner zielen auf ihren roten Laserpunkt und müssen nach einem Schritt neu zielen
- **R**: Nachladen (auch ungedeckt; bei leerem Magazin automatisch)
- Esc / P: Pause (Empfindlichkeit, Musik-Lautstärke und Optionen auch dort)
- M: alles stumm · **N: nur Musik an/aus** · F: FPS-Anzeige

Optionen: **Rohe Mausdaten** (ohne OS-Mausbeschleunigung, empfohlen) und **Leistungsmodus**
(niedrigere Auflösung für mehr FPS, z. B. auf Retina-Displays).

## Musik

Prozedural erzeugte Synthwave-Musik (WebAudio, keine Audiodateien). Startet nach dem ersten Klick.
Im Menü ruhig (Pad + Arpeggio, 100 BPM), im Spiel mit Bass und Drums; das Tempo steigt pro Welle
(110 BPM + 3 pro Welle, max. 150), ab Welle 3 kommen offene Hi-Hats, ab Welle 5 ein zweites Lead dazu.
Lautstärke im Menü oder in der Pause einstellbar.

## Sektoren

50 Wellen in 10 Sektoren à 5 Wellen, jeder mit eigener Optik. Nach jedem geschafften Sektor gibt es ein Herz
und einen Speicherpunkt: Neue Runs können dann ab diesem Sektor starten (mit Startpaket-Karten, etwas weniger Chips).

## Stationen

Nach jeder Welle fährt die Kamera zum nächsten, zufällig erzeugten Abschnitt mit neuer Deckung und Neonfarbe.

## Health, Armor & Shield
100 HP statt Herzen. Der **Energy Shield** blockt pro Ladung einen ganzen Treffer und lädt nach, die **Combat Suit** hat
Panzerplatten, die je einen Treffer um einen festen Wert senken. Beides startet auf Stufe 1 (1 Ladung, 1 Platte) und wird
im Shop › Gear ausgebaut. Nach jeder Welle gibt es 2 Mods und 1 Versorgung (Health Pack, Armor oder Shield Repair).

## Waffen
Energiewaffen: Ion-Pistole (Start), dazu in der Werkstatt Impulsgewehr (3er-Salve), Plasma-Sturmgewehr (vollautomatisch,
Hitze statt Magazin), Präzisionsgewehr und Streu-Blaster. Vor dem Start wählst du ein **Loadout aus 2 Waffen** (Slot 1 Einhandwaffe, Slot 2 Gewehr), im Spiel
wechselt **Q / Mausrad**. Außerdem Schwerer Blaster (Krit ×3) und Railgun (aufladen, durchschlägt alles).
**Granaten** auf der rechten Maustaste: Explosion, EMP (Roboter starten neu), Mörser (trifft hinter Deckung).
Nach jedem Sektor stellst du in der **Waffenkammer** dein Loadout neu zusammen. Jede Waffe hat Feuerrate, Streuung (wächst bei Dauerfeuer, Kreis am Fadenkreuz), Rückstoß
und Reichweite – gezielte Schüsse schlagen Dauerfeuer.

## Upgrades & Werkstatt

- Nach jeder Welle **1 aus 3 Karten** wählen (Fadenkreuz-Klick oder 1/2/3, R = neu ziehen); alle 5 Wellen eine Kiste
- 23 Karten in 4 Seltenheiten (gewöhnlich, selten, episch, legendär), Stufen I–III, verfluchte Karten mit Risiko
- **Chips** aus dem Wellenmodus in der **Werkstatt** (Menü) gegen dauerhafte Verbesserungen und neue Karten tauschen
- Start bewusst schwer (3 Herzen), Fortschritt über die Werkstatt. Der Reaktionstest bleibt ohne Upgrades


**Waffen-Upgrades:** Nach jeder Welle gibt es Loot in 5 Stufen (Standard bis Mythisch) aus 6 Kategorien – Munition,
Visier, Lauf, Generator, Chip, Energiezelle. Pro Waffe ein Upgrade je Kategorie, einbauen oder einlagern; alles bleibt
dauerhaft erhalten. Gute Treffer- und Krit-Quoten erhöhen das Fundglück.
In der **Werkstatt** baust du Teile um (Waffe → Platz → Teil), kombinierst 2 gleiche zur nächsten Stufe und zerlegst überzählige
in Fragmente, mit denen du gezielt Standard-Teile kaufst.

- **Munition:** Ring ums Fadenkreuz, Display auf der Waffe und Zahl unten rechts; die letzten 3 Schuss
  werden rot, bei 0 erscheint „NACHLADEN ▼“ am Fadenkreuz
- **Kritische Treffer:** rote Schwachstellen (Auge, Brustkern oder Energiezelle an der Schulter)
  machen doppelten Schaden. Krits in Serie steigern Ton und Punkte: HEADHUNTER, SNIPER, DEAD EYE
- **Mehrfach-Kills** innerhalb von 0,9 s: DOUBLE, TRIPLE, QUAD KILL, RAMPAGE
- **Combo-Meilensteine** 10–100 (SHARP … PERFECTION) und Reaktions-Boni LIGHTNING, REFLEX MASTER, JUST IN TIME

## Sound
Effekte aus CC0-Samples (OpenGameArt: rubberduck, Kenney) plus Synthese, Gegnerangriffe mit eigenem Klang je Art
und aus der richtigen Richtung. Quellen und Neu-Bauen: `audio/sfx/README.md`.

## Ansager
Englischer Arena-Ansager für Meilensteine (Combo, Krit-Serien, Multikills, Reaktion), Wellenablauf und Warnungen.
Wichtiges hat Vorrang, verpasste Ansagen verfallen, alles erscheint zusätzlich als Text. Einstellbar unter
Einstellungen → Audio (Alles / Nur Ablauf & Warnungen / Aus).

**Eigene Aufnahmen:** Dateien nach `audio/ann/` legen (Namen siehe `audio/ann/README.md`, Varianten `_2`, `_3` …),
dann `python3 tools/ann_manifest.py` ausführen. Fehlende Ansagen spricht weiter die Browser-Stimme.
Die aktuellen Aufnahmen sind mit Kokoro TTS generiert (`tools/ann_voice.py`, Kokoro-82M von hexgrad, Apache 2.0).

## Gegner

- **Roboter** tauchen hinter Kisten auf und laden einen Schuss auf → Reaktion
- **Drohnen** fliegen frei herum → Tracking
- **Grüne Drohnen** nicht treffen → Impulskontrolle
- **Goldene Kristalle** → Bonus und Extraleben
- **Schild-Roboter** (ab Welle 6) und **Kamikaze-Drohnen** (ab Welle 11)
- **Flammenwerfer-Bots** (ab Level 16): orange Boden = Position wechseln · **Tesla-Spulen** (ab Level 21): Blitz = abtauchen

## Bosse

Jedes Sektor-Finale (alle 5 Wellen) ist ein Bosskampf mit Lebensbalken und Phasen:
- **Welle 5 – Bulwark:** Schild-Mech mit rotierenden Schildplatten, Kern in der Brust, Salven aus zwei Kanonen
- **Welle 10 – Hive:** Mutterschiff, schickt Kamikaze-Drohnen los. Erst die 4 Triebwerke zerstören, dann öffnet
  sich der Kern zum Angriff

## Tests

`tests/smoke_test.py` spielt das Spiel headless mit Playwright an und speichert Screenshots:

```
pip install playwright && playwright install chromium
python3 tests/smoke_test.py
python3 tests/update_test.py   # Update-Check / Auto-Reload
```

Der Test blockiert das CDN (prüft den Offline-Start), misst den Lebensverlust in Welle 1
ohne Gegenwehr und spielt den Reaktionstest per Auto-Aim durch. Dafür stellt `index.html?test`
einen kleinen Hook `window.__ra` bereit.
