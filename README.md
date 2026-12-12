# Reflex Arena

Arcade-Aim-Trainer im Stil klassischer Lightgun-Shooter (Time Crisis / Virtua Cop).
Fokus: Reaktionszeit und Hand-Auge-Koordination.

## Starten

`index.html` im Browser öffnen (Chrome, Edge, Firefox, Safari). Läuft auf Mac und Windows,
keine Installation nötig. Three.js wird vom CDN geladen, beim ersten Start braucht es also Internet.

## Steuerung

- Maus: zielen · Linksklick: schießen
- Rechtsklick oder Leertaste halten: Deckung (lädt nach)
- Esc / P: Pause · M: Ton an/aus

## Gegner

- **Roboter** tauchen hinter Kisten auf und laden einen Schuss auf → Reaktion
- **Drohnen** fliegen frei herum → Tracking
- **Grüne Drohnen** nicht treffen → Impulskontrolle
- **Goldene Kristalle** → Bonus und Extraleben

## Tests

`tests/smoke_test.py` spielt das Spiel headless mit Playwright an und speichert Screenshots:

```
pip install playwright && playwright install chromium
npm i three@0.128.0   # lokale Kopie, falls das CDN nicht erreichbar ist
python3 tests/smoke_test.py
```
