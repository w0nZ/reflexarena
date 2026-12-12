# Reflex Arena

Arcade-Aim-Trainer im Stil klassischer Lightgun-Shooter (Time Crisis / Virtua Cop).
Fokus: Reaktionszeit und Hand-Auge-Koordination.

## Starten

`index.html` im Browser öffnen (Chrome, Edge, Firefox, Safari). Läuft auf Mac und Windows,
keine Installation nötig. Three.js liegt in `vendor/`, das Spiel läuft also auch offline
(Fonts fallen ohne Internet auf Systemschriften zurück).

## Modi

- **Wellen:** Arcade-Modus mit Deckung, Gegenfeuer und steigendem Tempo
- **Reaktionstest:** 60 Sekunden, je ein Pop-up-Ziel mit zufälliger Wartezeit, kein Gegenfeuer.
  Auswertung: Ø, Median, beste Zeit, Streuung (σ), Treffer, Verpasst, Trefferquote

## Statistik

Im Menü unter **Statistik**: Verlauf aller Runden (lokal im Browser gespeichert) mit Diagramm,
gleitendem Durchschnitt und Trend, getrennt nach Modus.

## Steuerung

- Maus: zielen · Linksklick: schießen
- Rechtsklick oder Leertaste halten: Deckung (lädt nach)
- Esc / P: Pause (Empfindlichkeit und Optionen auch dort) · M: Ton an/aus · F: FPS-Anzeige

Optionen: **Rohe Mausdaten** (ohne OS-Mausbeschleunigung, empfohlen) und **Leistungsmodus**
(niedrigere Auflösung für mehr FPS, z. B. auf Retina-Displays).

## Gegner

- **Roboter** tauchen hinter Kisten auf und laden einen Schuss auf → Reaktion
- **Drohnen** fliegen frei herum → Tracking
- **Grüne Drohnen** nicht treffen → Impulskontrolle
- **Goldene Kristalle** → Bonus und Extraleben

## Tests

`tests/smoke_test.py` spielt das Spiel headless mit Playwright an und speichert Screenshots:

```
pip install playwright && playwright install chromium
python3 tests/smoke_test.py
```

Der Test blockiert das CDN (prüft den Offline-Start), misst den Lebensverlust in Welle 1
ohne Gegenwehr und spielt den Reaktionstest per Auto-Aim durch. Dafür stellt `index.html?test`
einen kleinen Hook `window.__ra` bereit.
