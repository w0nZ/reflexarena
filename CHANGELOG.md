# Changelog

Version steht in `index.html` (`const VERSION`) und wird im Menü angezeigt.
Jede Version hat ein Git-Tag `vX.Y.Z`.

## 0.6.0 – 12.12.2026
- Gegnerschüsse sind sichtbare Projektile (0,3 s Flugzeit, ab Welle 9 0,22 s); der Treffer
  zählt erst beim Einschlag → Ausweichen in letzter Sekunde möglich
- Rote Warnung ab Beginn des Aufladens (schwach → stark), voll während ein Projektil fliegt
- Lade-Ton pro Gegner, steigend, links/rechts nach Position
- „AUSGEWICHEN!“ mit Sound, Zähler in der Auswertung
- Aufladezeit neu: `max(0.45, 1.6 - (wave-1)*0.13)` s

## 0.5.0 – 12.12.2026
- Versionsanzeige im Menü
- Update-Check (nur gehostet, nicht unter `file://`): neue Version wird im Menü automatisch
  neu geladen (`?v=` gegen Cache), in Pause/Ergebnis erscheint ein Hinweis, nie mitten im Spiel

## 0.4.0 – 12.12.2026
- Statistik-Bildschirm: Kacheln, Verlaufsdiagramm mit gleitendem Ø, Tabelle, Verlauf löschen

## 0.3.0 – 12.12.2026
- Szene steht beim Zielen still (kein Kamera-Mitdrehen/Wippen), Rückstoß und Kill-Wackeln
- Optionen: rohe Mausdaten, Leistungsmodus; FPS-Anzeige (F)

## 0.2.0 – 12.12.2026
- Reaktionstest-Modus (60 s), Rundenverlauf in `localStorage`
- Welle 1–2 entschärft, Empfindlichkeit auch in der Pause, Three.js lokal (offline)

## 0.1.0 – 12.12.2026
- Erster spielbarer Prototyp (Wellenmodus)
