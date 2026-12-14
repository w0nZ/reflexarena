# Changelog

Version steht in `index.html` (`const VERSION`) und wird im Menü angezeigt.
Jede Version hat ein Git-Tag `vX.Y.Z`.

## 0.34.0 – 14.12.2026
Granaten 2.0:
- **AIRBURST:** geworfene Granate in der Luft abschießen → zündet sofort mit +50 % Radius, +150 Punkte, Einblendung.
  Granaten fliegen langsamer und blinken (gut zu treffen); Schnellwurf G + Schuss ist die Kombo
- **Frag/Mörser:** Radius 3,5 m, innerhalb von 60 % des Radius tödlich, außen 60 % der Max-HP (mind. 2), Panzer bricht;
  Bosse 8 bzw. 5 Schaden. Mörser trifft weiter hinter Deckung
- **EMP:** Radius 6 m, Lähmung 3,5 s (Bosse 1,2 s), gelähmte Gegner nehmen **+50 % Schaden**, Schilde fallen,
  Drohnen stürzen ab und zerschellen, Kamikaze explodieren sofort
- **Spektakel:** Feuerball, Bodenring, Brandfleck, Rauch, Lichtblitz, Hit-Stop, Kamera-Ruck; EMP-Kuppel mit Blitzbögen
- **Seltener, dafür stark:** 1 Ladung pro Welle (max. 2), +1 alle 15 Kills, im Shop der Waffenkammer für 15 ◆
- Auswertung zählt Airbursts
- **Reroll entfernt** (Taste R und Knopf in der Kartenwahl)

## 0.33.2 – 14.12.2026
- **Waffenkammer zwischen Sektoren wie der Arcade-Start:** Slot-Karten (Handwaffe, Gewehr, Granate, Gear) mit Auswahl darunter,
  Statuszeile (Health, Platten, Shield, Chips)
- **Workshop und Shop aus der Waffenkammer** erreichbar (Rücksprung zur Waffenkammer): Mods umbauen, Waffen/Gear kaufen –
  Gear-Upgrades wirken sofort (neue Platten/Ladungen sind gefüllt)
- **Shop › Supplies** (nur in der Waffenkammer, wirken sofort): Medkit +40 HP (25 ◆), Armor Repair Kit = alle Platten (20 ◆),
  Shield Repair Kit = alle Ladungen (20 ◆)
- Die Chips des laufenden Runs werden beim Betreten der Waffenkammer gutgeschrieben und sind sofort ausgebbar (keine doppelte Gutschrift am Ende)

## 0.33.1 – 14.12.2026
- **Granate als Slot 3 (wie CS):** Tasten 1 = Handwaffe, 2 = Gewehr, 3 = Granate; Q/Mausrad wechselt durch alle drei.
  Mit Granate in der Hand wirft der Linksklick, danach geht es automatisch zur letzten Waffe zurück. G = Schnellwurf
- **Rechte Maustaste = Nachladen** (Standard; alte Belegung „Rechtsklick = Granate“ wird automatisch umgestellt)
- Waffenleiste mit Slot-Nummern und Granaten-Ladungen, Granaten-Modell in der Hand
- Shop: Mod Fragments unter den Chips, Kosten nur noch an den einzelnen Mods
- Handbuch › How to play: in 6 Boxen gegliedert (Controls mit Tasten, Shooting, Threats & targets, Health & gear,
  After each wave, Between runs)

## 0.33.0 – 14.12.2026
Health, Armor & Shield:
- **Health statt Herzen:** 100 HP, keine Regeneration. Gegnerschaden: Roboter 25, Späher/Drohne 15, Kamikaze 40,
  Flammenstrahl 35, Tesla-Blitz 30, Boss-Schüsse 12 (+1 % pro Level). HUD: Health-Balken mit Zahl, darunter Shield und Armor
- **Energy Shield:** jede Ladung blockt **einen ganzen Treffer**; eine Ladung lädt nach X s ohne Treffer nach (L1: 10 s)
- **Combat Suit:** jede Panzerplatte senkt **einen Treffer** um einen festen Wert und bricht dann (L1: −8 → Roboterschuss 17);
  senkt außerdem die Chance auf gegnerische **Volltreffer (×1,5)** von 20 % auf bis zu 4 %
- **Start mit 1 Platte und 1 Shield-Ladung**, Ausbau in **Shop › Gear** (je Stufe 2–5: 80/180/350/600 Chips) mit Tabelle aller Werte
- **Nach jeder Welle: 2 Mods + 1 Versorgung** – Health Pack, Armor Repair oder Shield Repair, Stufe wie bei Mods
  (Level + Treffer-/Krit-Quote; Mythic z. B. Overheal bis 125)
- **Spieler-Karten und Perks entfernt** (Shop: nur noch Weapons inkl. Granaten, Gear, Mods). Dafür ausgegebene Chips
  werden **einmalig erstattet** (Hinweis im Menü)
- Heilung: Herz-Drohne +25, Sektor geschafft +25, Vampire Rounds +5; grüne Drohne getroffen −20

## 0.32.0 – 14.12.2026
English & Mods:
- **Spiel komplett auf Englisch:** Menüs, HUD, Einblendungen, Handbuch, Gegner, Karten, Mods, Auswertung, Statistik,
  Einstellungen, Tastenbelegung; Zahlen/Datum im englischen Format. Waffen: Spark Sidearm, Verdict Hand Cannon …;
  Mods: Piercing/Explosive/Arc/Ricochet/Vampire Rounds, Laser Sight, Targeting Computer, Long Barrel, Spread Barrel,
  Burst Barrel, Power Core, Capacitor, Speed/Reload/Recycler Chip, Extended Cell, Cooling Cell; Stufen Standard, Rare,
  Epic, Legendary, Mythic; Plätze Ammo, Sight, Barrel, Generator, Chip, Power Cell
- **Workshop mit zwei Reitern:** *Weapons* (Waffe = Filter, nur passende Mods; Install / Move here / Remove, kein
  Zerlegen/Kombinieren) und *Mods* (Sammlung mit Filtern als Dropdowns: Waffe, Slot, Rarity, „Combinable only“;
  ein Eintrag pro Mod-Typ und Stufe mit Zähler ×n, verbaute ausgegraut „installed: …“; Combine 2 → nächste Stufe, Salvage)
- **Shop › Mods** neu: kurze Erklärung, nach Slot gruppiert, „owned ×n“, „Buy · 6 ◇“, nach dem Kauf Knopf zum Workshop.
  Fragmente heißen jetzt **Mod Fragments (◇)**
- **Fix Balancing:** Die Schadenswerte aus 0.31.1 waren nicht wirksam (das Skript hatte die Werte-Balken statt des Schadens
  geändert). Jetzt wirklich: Spark 0,8 · Hand Cannon 1,0 (Krit ×3) · Pulse 1,2 ×3 · Auto 1,1 · Scout 3 · Scattergun
  6 × 1,6 · Railgun 9. Bot ab Level 26 (60 s): Spark 35 Kills, Hand Cannon 37, Pulse 53, Scout 59, Auto 41, Scattergun 39

## 0.31.1 – 14.12.2026
Fixes & Balancing (Feedback Fabian):
- **Werkstatt:** Das Lager zeigt jetzt **alle eigenen Teile** – auch die an anderen Waffen verbauten („verbaut: …“,
  Knopf „Hierher umbauen“). Vorher war es leer, sobald alles verbaut war. Leeres Lager mit Hinweis und Knopf zum Shop;
  im Shop › Teile steht „kaufen 6 ◇“
- **Kein Startpaket mehr** beim Einstieg in späteren Sektoren – Karten und Loot gibt es nur nach geschafften Wellen
  (späterer Einstieg weiterhin −25 % Chips)
- **Spinne (Läufer) mit 8 Beinen**, Gang im Dreibein-Wechsel
- **Mortar Shell trifft zuverlässiger hinter Deckung:** landet beim ersten Gegner, an dem die Ziellinie vorbeiläuft – auch hinter
  mehreren Kisten (vorher oft zu kurz hinter der ersten Kiste)
- **Englische Waffennamen:** Spark Sidearm, Verdict Hand Cannon, Helix Pulse Rifle, Magma Auto Rifle, Horizon Scout Rifle,
  Havoc Scattergun, Comet Railgun; Granaten Frag Grenade, EMP Grenade, Mortar Shell
- **Balancing:** Einhandwaffen sind Einstiegswaffen, Gewehre machen deutlich mehr Schaden. Spark Sidearm 0,8 · Hand Cannon
  0,8 (Krit ×3 – nur mit Krits stark) · Pulse 1,1 ×3 · Auto 1,1 · Scout 3 · Scattergun 6 × 1,6 · Railgun 9.
  Bot ab Level 26 (60 s): Sidearm 36 Kills, Hand Cannon 40, Pulse 47, Scout 50

## 0.31.0 – 14.12.2026
Menü & Werkstatt:
- **Startbildschirm aufgeräumt:** zwei Kacheln **ARCADE** und **AIM TRAINER**, darunter Shop · Werkstatt · Handbuch ·
  Statistik · Einstellungen. Loadout, „Start ab“ und Tasten-Hinweise sind vom Startbildschirm verschwunden
  (Tasten stehen im Handbuch)
- **Arcade-Einsatzvorbereitung:** Sektor-Karten (Name, Level, Neues, Boss, Startpaket; nicht erreichte verdeckt) und
  Slot-Karten für Einhandwaffe, Gewehr und Granate mit Bild und eingebauten Upgrades – Klick öffnet die Auswahl als Karten
- **Aim Trainer:** Auswahl als Karten mit Rekord; „Reaktion Pro“ und „Aimtest“ als „bald“ markiert
- **Shop** (kaufen): Waffen · Granaten · Karten · Verbesserungen (vorher „Upgrades“) · Teile (gegen Fragmente)
- **Werkstatt** (umbauen) neu: Waffe wählen → Platz anklicken (filtert das Lager) → Teil einbauen. Gleiche Teile
  gestapelt (×2), direkte Knöpfe für Einbauen, Kombinieren und Zerlegen, Ausbauen am Platz
- „Wellen“ heißt überall **Arcade**

## 0.30.0 – 14.12.2026
Werkstatt-Schmiede:
- Reiter **Schmiede** (vorher „Ausrüstung“): Platz an einer Waffe oder Teil im Lager anklicken → Aktionen im Detailfeld
- **Einbauen / Ausbauen:** Teile aus dem Lager in passende Waffen einbauen, verbaute Teile zurück ins Lager
- **Fusion:** 2 gleiche Teile derselben Stufe → nächste Stufe (20 / 50 / 120 / 300 Chips); ist eins davon verbaut, bleibt
  das Ergebnis dort verbaut. Lager-Teile mit möglichem Partner sind markiert („⚡ Fusion“)
- **Zerlegen:** Lager-Teile in **Fragmente** (1 / 3 / 8 / 20 / 50 je Stufe)
- **Fragment-Shop:** beliebiges Standard-Teil für 6 Fragmente (Schutz vor Pech)

## 0.29.1 – 14.12.2026
- **Fix (wichtig):** Gefundene Waffen-Upgrades gingen nach dem Neuladen der Seite verloren – der Spielstand wurde
  geladen, bevor die Upgrade-Liste definiert war. Dadurch wurden auch **in der Werkstatt freigeschaltete Karten** beim
  Neuladen nicht übernommen. Beides wird jetzt wieder korrekt geladen

## 0.29.0 – 14.12.2026
Waffen-Upgrades 2.0 (Loot):
- **Loot statt Mod-Karten:** nach jeder Welle meist Waffen-Upgrades in **5 Stufen** – Standard, Selten, Episch, Legendär,
  Mythisch (Mythisch nur aus Sektor-Kisten ab Sektor 6, mit Sondereffekt). Daneben weiter Spieler-Karten
- **6 Kategorien, pro Waffe eins je Kategorie:** Munition, Visier, Lauf, Generator, Chip, Energiezelle. Nach der Wahl:
  an Waffe 1 oder 2 **einbauen** (altes Teil kommt ins Lager) oder **einlagern**. Alles bleibt **dauerhaft** erhalten
- **Upgrades:** Munition Durchschlag, Explosiv, Blitz, Ricochet, Vampir · Visier Laserpointer, Zielcomputer · Lauf
  Langer Lauf (Reichweite), Streu-Lauf, Salven-Lauf · Generator Power Core, Kondensator · Chip Speed, Lade-Chip, Recycler ·
  Energiezelle Große Energiezelle, Kühlzelle
- **Spezialmunition:** Standard = 1 Spezialkugel pro Magazin, Selten 2, Episch 3, Legendär jede 2., Mythisch jede;
  Spezialkugeln farbig im Munitionsring und mit eigener Leuchtspur
- **Fundglück:** höhere Stufen werden mit dem Level häufiger; Trefferquote ab 70 %, Krit-Quote ab 40 % und perfekte Wellen
  geben Bonus (ab 4 Kills), Anzeige auf dem Loot-Bildschirm
- **Sichtbar:** jede Kategorie hat einen festen Platz am Waffenmodell (Farbe = Stufe), Symbole in der Waffenleiste
- **Werkstatt → Ausrüstung:** alle Waffen mit ihren 6 Plätzen und das Lager (Umbauen/Kombinieren folgt mit der Schmiede)
- Entfernt: alte Mod-Karten (Extended Mag, Piercing Rounds, Overcharge, Last Word, Chain Lightning …), Vampire-Karte und
  die Set-Boni (werden in v0.31 durch Element-Kombos ersetzt)

## 0.28.0 – 14.12.2026
Neue Gegner:
- **Flammenwerfer-Bot** (ab Level 16): lädt ohne Laser auf – dafür glüht der Boden vor dir orange (folgt dir beim Laden).
  Dann 1,4 s Flammenstrahl, der langsam nachschwenkt. **Nur Positionswechsel hilft, Ducken nicht.**
  Schwachstelle: Brennstofftank an der Schulter. 2 HP, 150 Punkte
- **Tesla-Spule** (ab Level 21): fährt aus dem Boden, lädt knisternd mit Blitzbögen auf und schlägt mit einem Blitz zu,
  der dir überallhin folgt. **Nur Ducken hilft.** Versinkt nach 3 Blitzen; beim Zerstören springt die Entladung auf
  2 Gegner in der Nähe über. Schwachstelle: Kugel an der Spitze. 3 HP, 200 Punkte. EMP entlädt sie sofort
- Eigene Sounds (Zünden + Fauchen, Knistern + Donner), Ansagen „Flamethrower units detected“ / „Tesla coil detected“,
  Handbuch-Einträge mit 3D-Vorschau, Testmodus-Spawns

## 0.27.0 – 13.12.2026
Karten 2.0:
- **Zwei Kartenarten:** **Waffen-Mods** (Extended Mag, Speed Loader, Armor Piercer, Piercing Rounds, Overcharge, Last Word,
  Recycler, Ricochet, Chain Lightning, Extra Pellets) und **Spieler-Karten** (alles andere, wirkt global). Kartenfront zeigt die Art
- **Mods gehören zu einer Waffe:** nach der Wahl eines Mods fragt das Spiel „Auf welche Waffe?“ (Klick oder Taste 1/2).
  Max. **3 verschiedene Mods pro Waffe**, Mods bleiben für den Run an der Waffe – auch nach einem Tausch in der Waffenkammer
- **Mods sichtbar:** leuchtende Aufsätze am Waffenmodell (größer mit jeder Stufe) und Symbole in der Waffenleiste;
  die Pause listet Spieler-Karten, Mods je Waffe und aktive Sets
- **Neue waffenspezifische Karten** (frei, sobald die Waffe gekauft ist): Ion Focus (Pistole, Krits bis 3,5×),
  Burst Amplifier (Impulsgewehr, 4er-/5er-Salve), Heat Sink (Sturmgewehr), Overload (Schwerer Blaster, Krit-Kill explodiert),
  High Voltage (Präzisionsgewehr, mehr Schaden + Durchschlag), Capacitor (Railgun lädt schneller)
- **Set-Boni** (3 Karten eines Sets): Precision (Schwachstellen heller), **Adrenaline** (Feuerrate +15 %),
  **Bastion** (+1 Schild pro Welle, länger unverwundbar), **Breach** (Explosionen +30 %, Granaten-Maximum +1);
  Karten zeigen ihren Set-Fortschritt, neue Ansagen

## 0.26.0 – 13.12.2026
Übersicht:
- **Ion-Pistole schwächer:** Schaden 0,8 statt 1 – ein Körpertreffer reicht nicht mehr für einen Roboter, ein Krit schon
- **Loadout als Karten** statt Auswahllisten (Menü und Waffenkammer): Slot 1 Einhandwaffe, Slot 2 Gewehr, Granate
- **Werkstatt mit Tabs:** Waffen · Granaten · Upgrades · Karten; Waffen/Granaten als Karten mit 3D-Vorschau,
  Beschreibung, Werte-Balken (Schaden, Feuerrate, Reichweite, Genauigkeit, Munition), Stärken/Schwächen und „Trainiert“;
  Karten nach Seltenheit gruppiert mit Fortschritt
- **Handbuch** (vorher Enzyklopädie) mit Reitern: Anleitung · Gegner · Bosse · Besondere Ziele · Waffen · Granaten;
  alle Karten gleich groß. Die Anleitung ist aus den Einstellungen ins Handbuch gewandert und überarbeitet
  (Steuerung, Kampf, Ausrüstung, Ablauf)

## 0.25.1 – 13.12.2026
- Loadout nach Waffenart: **Slot 1 = Einhandwaffe** (Ion-Pistole oder Schwerer Blaster), **Slot 2 = Gewehr**
  (Impulsgewehr, Plasma-Sturmgewehr, Präzisionsgewehr, Streu-Blaster oder Railgun) – im Menü und in der Waffenkammer;
  gekaufte Waffen kommen automatisch in ihren Slot
- Fix Mörser: zielt man auf eine Kiste, landet er jetzt hinter der Deckung (traf vorher oft knapp vor dem Roboter)

## 0.25.0 – 13.12.2026
Waffen 3 – Granaten & Waffenkammer:
- **Schwerer Blaster** (250 Chips): 6 Schuss, langsam, Krits machen **dreifachen** Schaden
- **Railgun** (300 Chips): Taste halten lädt auf (0,8 s, Spulen glühen, Kreis am Fadenkreuz zieht sich zusammen),
  Loslassen feuert. Schaden 30–100 % je nach Ladung (voll: 5, Krit 10), **durchschlägt alles** – Gegner, Schilde und Deckung
- **Granaten auf der rechten Maustaste** (oder G): 2 Ladungen pro Welle (max. 3), +1 alle 10 Kills; Anzeige über der Waffenleiste
  - Explosionsgranate (Start): Flächenschaden am Einschlag
  - EMP-Granate (150 Chips): Roboter im Umkreis starten 1,5 s neu – Aufladen bricht ab, Schilde fallen; Bosse 0,5 s
  - Mörser (200 Chips): hoher Bogen, schlägt nach ca. 1 s ein und trifft auch Gegner hinter Kisten
- **Waffenkammer** nach jedem Sektor: Loadout (2 Waffen + Granate) neu wählen, alle Waffen werden aufgefüllt
- Menü-Loadout mit Granaten-Auswahl, Werkstatt mit Granaten

## 0.24.0 – 13.12.2026
Waffen 2 – Energiewaffen:
- **Energie-Look:** alle Waffen mit leuchtenden Akzenten und Leuchtspur in Waffenfarbe, neue Namen und Energie-Sounds
  (Zap-Schicht + Wucht): **Ion-Pistole**, **Präzisionsgewehr**, **Streu-Blaster**
- **Loadout:** vor dem Start 2 der gekauften Waffen wählen (Menü, Zeile „Loadout“), Q/Mausrad wechselt zwischen beiden;
  neu gekaufte Waffen rücken in einen freien Slot
- **Impulsgewehr** (200 Chips): 3er-Salve pro Klick, 24 Schuss; eine volle Salve erledigt auch gepanzerte Roboter.
  Die Salve zählt als ein Schuss (Treffer, wenn eine Kugel trifft)
- **Plasma-Sturmgewehr** (200 Chips): vollautomatisch (Taste halten), **Hitze statt Magazin** – nach ca. 2 s Dauerfeuer
  überhitzt es und ist ca. 1,5 s gesperrt; kühlt nach kurzer Feuerpause ab. Ring/Leiste zeigen die Hitze, die Plasmakammer glüht
- Karten: Extended Mag (Impulsgewehr +9, Sturmgewehr weniger Hitze), Speed Loader (schneller abkühlen), Recycler (Krit kühlt)
- Reaktionstest immer mit der Ion-Pistole

## 0.23.1 – 13.12.2026
Korrekturen (Feedback Fabian):
- Ansager: nach jeder Welle „Wave survived“ bzw. „Perfect wave“; „Sector cleared“ / „Sector clean“ nur noch nach einem
  abgeschlossenen Sektor (vorher konnte „Sector clean“ als Variante nach normalen Wellen kommen)
- Zählung: Wellen laufen pro Sektor von 1 bis 5 („Sektor 4 · Welle 1“), die Gesamtzahl heißt **Level** (Sektor 4 Welle 1 =
  Level 16). HUD „SEKTOR 4 · WELLE 1 · LVL 16“, Ansage „Wave 1“, Auswertung/Statistik/Enzyklopädie/Testmodus mit Level

## 0.23.0 – 13.12.2026
Waffen 1:
- **Gewehr** (150 Chips) und **Schrotflinte** (250 Chips) in der Werkstatt kaufbar, Wechsel mit **Q / Mausrad**
  (Mausrad ↑ = vorige Waffe), eigene Modelle und Sounds, Magazinstand bleibt je Waffe erhalten
  - Pistole: 8 Schuss, Allrounder, mittlere Distanz
  - Gewehr: 5 Schuss, doppelter Schaden, durchschlägt das erste Ziel, auf jede Distanz genau, langsam, starker Rückstoß
  - Schrotflinte: 5 Schuss, 6 Schrotkugeln im Kegel, stark auf kurze Distanz, auf weite Distanz kaum Schaden
- **Feuerrate** für alle Waffen (auch die Pistole, max. ca. 6 Schuss/s)
- **Streuung wie in CS:** jeder Schuss vergrößert die Streuung, in Pausen erholt sie sich; der gestrichelte Kreis am
  Fadenkreuz zeigt die aktuelle Streuung (Schrotflinte: Kegel)
- **Rückstoß:** bei schnellem Feuern wandert der Treffpunkt sichtbar nach oben und kehrt in Pausen zurück
- **Reichweite:** Schaden fällt je Waffe mit der Distanz ab (Schadenszahlen mit Nachkommastelle)
- Karte „Scatter Shot“ wird zu **„Extra Pellets“** (+2 Schrotkugeln pro Stufe, nur mit Schrotflinte im Kartenpool);
  Extended Mag gibt Gewehr/Schrotflinte +2 statt +3
- Reaktionstest bleibt bei der Pistole, ohne Streuung und Rückstoß (Messwerte vergleichbar)
- Auswertung: Kills je Waffe (auch im Verlauf)

## 0.22.0 – 13.12.2026
Sound 2.0:
- **Echte Samples** (CC0, OpenGameArt: rubberduck, Kenney) statt reiner Synthese, geschichtet mit Synthese-Knall/Sub:
  wuchtigerer Schuss, metallische Treffer, Explosionen mit Hall, Nachlade-Geräusche, Glasbruch bei „Combo lost“
- **Gegnerangriffe klingen je Art anders** und kommen aus der richtigen Richtung (Stereo): Laser (Roboter),
  heller Laser (Drohne), schwerer Laser (Hive-Kern), Kugelfeuer (Bulwark), Plasma (langsame Hive-Kugel), große
  Explosion (Kamikaze, Triebwerke, Karten-Explosionen), Blitz (Chain Lightning)
- Vorbereitet für kommende Gegner: Blitz-Knistern (Tesla) und Flammenwerfer-Fauchen
- Kompressor auf den Effekten (mehr Wucht ohne Übersteuern) und kurzer Hall für große Sounds
- Testmodus: „Sound-Test“ im Menü spielt jeden Effekt einzeln
- Samples liegen als MP3 in `audio/sfx/` (auch für Godot nutzbar), gebündelt in `bank.js` (233 KB); `tools/sfx_build.py`

## 0.21.1 – 13.12.2026
Hive schwerer (Feedback Fabian: Phase 1–2 zu einfach):
- **Kleinere Krit-Zone:** Triebwerke haben einen großen orangen Ring (normaler Schaden) und einen kleinen roten Kern (Krit)
- **Mehr Bewegung:** Phase 1 schwebt weiter und schneller hin und her, Phase 2 mit unregelmäßigen Ausfallschritten
- **Langsame Kugeln:** Phase 1–2 feuert gelegentlich ein Triebwerk eine große, langsame Kugel auf deine Position
  (Triebwerk blinkt vorher weiß) – Positionswechsel weicht aus
- **Schilde ab Phase 2:** nur ein Triebwerk ist frei; nach 2 normalen Treffern oder 1 Krit wechseln die Schilde zufällig

## 0.21.0 – 13.12.2026
Boss Hive (Welle 10, Finale von Sektor 2):
- **Mutterschiff** mit 4 Triebwerken (je 10 HP, glühender Einlass = Krit) und Kern unter dem Rumpf (30 HP).
  Schwebt hin und her und kippt, wenn Triebwerke ausfallen. Rumpf und Flügel sind gepanzert (kein Schaden)
- **Beschwörung:** Kamikaze-Drohnen starten aus dem Hangar. Ab 2 zerstörten Triebwerken (Phase 2) schneller
  und mit Drohnen-Verstärkung
- **Phase 3 – Kern frei:** Die Klappe öffnet sich zum Angriff, der Kern feuert Salven (½ Herz pro Schuss) und ist nur
  dann verwundbar
- Stirbt Hive, stürzt der ganze Schwarm mit ab. 3000 Punkte, +40 Chips
- Neue Ansagen „Engine down“ / „Engine destroyed“ und „Core exposed“ (Kokoro-Stimme)
- Lebensbalken zeigt die Phasen-Marken passend zum jeweiligen Boss; Enzyklopädie-Eintrag mit 3D-Vorschau,
  Testmodus: „Boss: Hive“ spawnen

## 0.20.1 – 13.12.2026
- **Ansager mit echter Stimme:** alle 100 Ansagen als Aufnahmen (Kokoro TTS, Stimme Bella mit Arena-Effekt) statt
  Browser-Sprachausgabe; Generator `tools/ann_voice.py`
- Fix: Manifest erkannte `countdown_1…3` fälschlich als Varianten von `countdown`

## 0.20.0 – 13.12.2026
Ansager & Feedback 2.0:
- **Ansage-Steuerung:** Prioritäten (Warnung > Ablauf/Boss > Multikill > Reaktion > Combo > Krit), mind. 1,5 s Abstand,
  verpasste Ansagen verfallen statt sich zu stauen; Steigerungen (Double → Triple, Combo 20 → 30) dürfen unterbrechen.
  Musik wird beim Sprechen um ca. 40 % leiser. Mehrere Text-Varianten, ohne direkte Wiederholung
- **Combo-Meilensteine:** 10 Sharp, 20 Precise, 30 Deadly, 50 Flawless, 75 Untouchable, 100 Perfection (Bonus 25 × Combo);
  „Combo lost“, wenn eine Combo ab 20 reißt
- **Krit-Serien** heißen jetzt Headhunter (3), Sniper (5), Dead eye (8)
- **Multikills:** Double / Triple / Quad Kill / Rampage, Fenster 0,9 s (vorher 0,8 s; 1,2 s war laut Bot-Messung zu großzügig)
- **Reaktion:** LIGHTNING (Kill < 300 ms, +150), REFLEX MASTER (3 Kills < 400 ms in Folge, +300),
  JUST IN TIME (Gegner bei ≥ 85 % Ladung erledigt, +200). Label „BLITZ“ heißt jetzt FAST
- **Wellenablauf:** „Systems online“ + Countdown 3-2-1-Engage bei Run- und Sektorstart (auch Reaktionstest),
  sonst „Wave X … Engage“ ohne Wartezeit; „Last one“, „Wave clear“ / „Perfect wave“, „Sector cleared“,
  „Warning. Boss incoming“ mit Alarm, „Boss down“
- **Neue Gegnertypen** werden einmal pro Run angesagt (z. B. „Shield units detected“); beim allerersten Sichten
  erscheint unten links eine Info-Karte mit dem Tipp aus der Enzyklopädie
- **Warnungen:** Critical damage (letztes Herz), Friendly fire, Life restored, Second chance – immer auch als Textzeile
- **Einstellungen → Audio:** Ansager „Alles / Nur Ablauf & Warnungen / Aus“, im Reaktionstest nur Reaktions-Ansagen (Standard)
- **Auswertung:** Just in time, Lightning, Reflex master, max. Multikill (auch im Verlauf gespeichert)
- **Eigene Aufnahmen:** Ordner `audio/ann/` mit Liste aller Ansagen (`README.md`); Dateien ablegen,
  `python3 tools/ann_manifest.py` ausführen – vorhandene Aufnahmen haben Vorrang, der Rest bleibt Browser-Stimme

## 0.19.0 – 13.12.2026
Neue Gegner & halbe Herzen:
- **Halbe Herzen:** Angriffe machen je nach Gegner 1 oder ½ Herz Schaden. ½ Herz: Drohnen, Späher und
  Bulwark-Salvenschüsse (schwer zu treffen bzw. feuern oft). Herzanzeige mit vollen, halben und leeren Herzen
- **Schild-Roboter** (ab Welle 6): Energieschild vor dem Körper blockt Treffer (BLOCKED, bricht die Krit-Serie);
  zum Aufladen senkt er den Schild – dann ist das Auge frei. 150 Punkte, 1 Herz Schaden
- **Kamikaze-Drohne** (ab Welle 11, ab Welle 26 bis zu 2 gleichzeitig): rast piepend auf deine Position zu,
  folgt mit 0,3 s Verzögerung und explodiert an der Barriere (1 Herz). Schutz: abschießen (Explosion reißt
  Gegner in der Nähe mit), spät ausweichen oder in Deckung gehen
- Enzyklopädie: Einträge für beide, neue Zeile „Schaden“ bei allen Gegnern, Plätze für Roboterhund,
  Grashüpfer, Granaten-Bot, Self-Repair-Bot
- Testmodus: Schild-Roboter und Kamikaze-Drohne spawnbar

## 0.18.0 – 13.12.2026
Boss-System + erster Boss:
- **Boss-System:** Boss-Wellen als Sektor-Finale, Lebensbalken oben mit Name und Phasen-Markierungen,
  Phasenwechsel mit Schockwelle, Auftauch-Intro, mehrstufige Todes-Explosion, Musik schneller mit Zusatz-Ebene,
  Ansager „Boss incoming“, „Phase two/three“, „Boss defeated“; danach Sektor-Belohnung (Kiste)
- **Bulwark** (Welle 5): großer Schild-Mech mit rotem Kern als einziger Schwachstelle, rotierende Schildplatten
  blocken Treffer (brechen die Krit-Serie). Salven aus zwei Schulterkanonen, jeder Schuss zielt per Laser neu →
  pro Schuss ein Schritt ausweichen. Phase 1: 3 Platten, 3er-Salven · Phase 2 (< 66 %): 4 schnellere Platten,
  4er-Salven, Verstärkung · Phase 3 (< 33 %): Platten wechseln die Richtung, 5er-Salven. 50 HP, 2500 Punkte + 30 Chips
- Enzyklopädie-Eintrag Bulwark, Testmodus: Boss spawnen bzw. Startwelle 5
- Gemessen (Bot, 5 Herzen, weicht in eine Richtung aus): Kampf 23–30 s, 13–15 Ausweicher, 1–4 Treffer

## 0.17.0 – 13.12.2026
Treffer-Feedback (Feedback Raphael) & Ansager:
- **Jeder Treffer:** Gegner blitzt weiß auf und zuckt zurück, Funken am Trefferpunkt, **Schadenszahlen**
  (Krit groß/gold), Impact-Sound
- **Kill:** kurzes **Einfrieren** der Spielwelt (40 ms, Krit 70 ms, Mehrfach-Kill länger; Fadenkreuz, Eingaben
  und Reaktionszeit-Messung laufen weiter), **Trümmer** (Kopf, Arme, Rotoren fliegen weg), Schockwellen-Ring,
  Rauch, Kamera-Punch, Kill-Bestätigungston mit Bass, animierter Hitmarker (Krit mit Ring)
- **Große Combo-Anzeige** unten mittig: Krit-Serie in Farbstufen (Cyan → Gold → Orange mit Flammen →
  Pink mit glühendem Bildschirmrand ab 8), pumpt bei jedem Krit, darunter Combo + Multiplikator; bricht eine
  Serie ab 3 ab, zerspringt sie mit Glasbruch-Sound. Musik bekommt ab Serie 5 eine zusätzliche Ebene
- **Einblendungen** größer mit Speedlines und kurzer Zeitlupe; Mehrfach-Kills **DOUBLE / TRIPLE / QUADRA /
  PENTA KILL** (Fenster 0,8 s)
- **Ausweichen:** Whoosh, Mini-Zeitlupe, Streifeneffekt · **Getroffen:** Riss-Effekt, Herz zerspringt,
  Musik kurz gedämpft
- **Ansager** (Browser-Sprachausgabe, englisch, später durch Audiodateien ersetzbar) bei Highlights:
  Double/Triple/Quadra/Penta Kill, Sharp/Lethal/Flawless, Precision Build, Deflected, Second Chance,
  Sector Cleared, New Sector, Game Over, New Record
- **Einstellungen:** Bildschirmwackeln (0–100 %), Schadenszahlen an/aus, Blitze & Flimmern reduzieren,
  Ansager an/aus + Lautstärke + Test
- Technik: Partikel-Pool (stabile FPS bei vielen Effekten)

## 0.16.0 – 13.12.2026
- **Enzyklopädie** (Menü): Karten mit 3D-Vorschau aus den echten Modellen, Leben, Schwachstelle, ab Welle,
  Punkte, Verhalten, Tipp und Zähler („42× besiegt“). Bereiche Gegner, Bosse, Besondere Ziele.
  Gegner erscheinen nach dem ersten Abschuss, grüne Drohne / Herz-Drohne / goldener Kristall beim ersten
  Sichten; der Rest als Silhouette bzw. „???“ (inkl. Plätzen für geplante Gegner und die 6 Bosse).
  Fortschritt „x von 23 entdeckt“. Testmodus zeigt alles
- **Kiste = Sektor-Belohnung:** zusätzlich ein Chip-Paket (20 + 2 × Welle), Titel „SEKTOR-BELOHNUNG“

## 0.15.0 – 13.12.2026
Neuer Startbildschirm & Einstellungen:
- **Aufgeräumtes Hauptmenü:** Spielmodi, Sektor-Start, Werkstatt / Statistik / Einstellungen; Hinweis für
  neue Spieler auf die Anleitung
- **Einstellungen** (aus Menü und Pause erreichbar) mit Reitern:
  - **Steuerung:** jede Aktion frei belegbar (2 Belegungen je Aktion), auch Maustasten und Mausrad;
    Konflikte werden erkannt und getauscht; „Standard wiederherstellen“; Beschriftung passend zum
    Tastaturlayout (Chrome/Edge). Esc und Linksklick bleiben fest
  - **Maus:** Empfindlichkeit, rohe Mausdaten · **Grafik:** Leistungsmodus, FPS-Anzeige ·
    **Audio:** Musik, **neu: Effekt-Lautstärke**, Ton aus · **Anleitung:** Regeln mit aktueller Tastenbelegung
- Alle Hinweistexte (Nachladen, Kartenwahl, Pause) zeigen die aktuell belegten Tasten
- Standardbelegung erweitert: Pfeiltasten ←/→ zusätzlich für Positionswechsel

## 0.14.0 – 12.12.2026
Sektoren & Herzen:
- **10 Sektoren à 5 Wellen** mit eigener Optik (Kanten, Gebäude, Lichter, Himmel/Nebel, Boden):
  Neon-Distrikt, Industriezone, Hafenanlagen, Datenzentrum, Hochbahn, Reaktorkern, Untergrund, Dächer,
  Orbital-Aufzug, Overmind-Kern. HUD „SEKTOR 2 · WELLE 7“, Banner beim Sektorwechsel, Welle 5 = Sektor-Finale
- **Schwierigkeit auf 50 Wellen gestreckt** (Aufladezeit, Spawn-Tempo, Anzahl gleichzeitiger Schützen,
  Panzer, Extra-HP, Zielerfassung, Musik-Tempo bis 150 BPM in Welle 50); Gegner pro Welle max. 40
- **Sektoren als Speicherpunkte:** nach jedem geschafften Sektor ist der nächste als Start wählbar
  (Menü „Start ab“). Späterer Einstieg: Startpaket mit (Sektor − 1) Karten (max. 4), −25 % Chips
- **Herzen:** pinke **Herz-Drohne** (selten, schnell, +1 Herz), **+1 Herz nach jedem Sektor**,
  neue Karte **Medkit** (heilt sofort, Herz-Drohnen häufiger), Werkstatt **Zweite Chance**
  (einmal pro Run tödlichen Treffer mit 1 Herz überleben). Goldener Kristall gibt jetzt Punkte + 5 Chips statt Herz
- Testmodus: Herz-Drohne spawnbar, alle Sektoren wählbar

## 0.13.0 – 12.12.2026
- **Testmodus** über `index.html?dev` (online: `https://w0nz.github.io/reflexarena/?dev`):
  - Banner „TESTMODUS“, eigener Spielstand (`reflexArenaMetaDev`) – echter Fortschritt, Statistik und
    Rekorde bleiben unberührt, Runden werden nicht gewertet
  - Werkstatt mit ∞ Chips, alle Karten freigeschaltet
  - Menü: **Startwelle 1–50** (passende Station wird gebaut), **Unverwundbar**
  - Pause: **Karte geben**, **Gegner spawnen** (inkl. gepanzerter Roboter), **Welle überspringen**;
    im Spiel überspringt **K** die Welle

## 0.12.1 – 12.12.2026
- **Weicherer Ausweichschritt:** Ease-in-out über 0,15 s statt konstanter Geschwindigkeit, Kamera taucht
  in der Schrittmitte ca. 12 cm ab, leichte Neigung in Laufrichtung, Waffe zieht nach. Nach ca. 0,07 s ist
  man trotzdem aus der Schusslinie
- **Fix Ricochet/Chain Lightning bei Drohnen:** Reichweite war mit 8 m zu klein (Drohnen fliegen hoch/weit
  vorn) → Ricochet 25 m, Chain Lightning 15 m
- **Panzerung sichtbar:** gepanzerte Roboter mit goldenen Umrisskanten und leuchtenden Schulterplatten
  (verschwinden beim Knacken), gepanzerte Drohnen mit goldenem Ring; **Lebenspunkt-Balken** über jedem
  Gegner mit mehr als 1 HP

## 0.12.0 – 12.12.2026
Ausweichen überarbeitet (Feedback Fabian):
- **5 Positionen** (links, Mitte links, Mitte, Mitte rechts, rechts): **A** = einen Schritt nach links,
  **D** = einen nach rechts, **S** = Deckung. W entfällt (frei für später)
- **Schnellerer Schritt** (ca. 0,1 s) ohne automatisches Ducken – ausweichen statt abtauchen
- **Zielerfassung:** Gegner zeigen beim Aufladen einen roten Laser und einen leuchtenden Zielpunkt ca. 2 m vor dir. Nach deinem Schritt
  brauchen sie eine Reaktionszeit (0,4 s → min. 0,15 s) und schwenken dann begrenzt schnell nach;
  geschossen wird auf den Laserpunkt. Ist die Ladung fertig, steht das Ziel fest
- **Mindestabstand 0,45 s** zwischen Gegnerschüssen → keine unausweichlichen Doppeltreffer
- **Automatisch nachladen**, wenn das Magazin leer ist (R bleibt für taktisches Nachladen)
- GUI: Werkstatt-Karten nach Seltenheit sortiert (verfluchte zuletzt), Statistik-Boxen repariert
  (Klassenkonflikt mit den Upgrade-Karten, jetzt `.pcard`), FPS-Anzeige oben rechts
- Gemessen (Bot, Welle 4, je 3 Läufe): Schritt bei 50 % Ladung → Gegner treffen 18 % statt 52 %;
  bei 75 % → 6 % statt 8 %; sehr früher Schritt (30 %) → 39 % statt 30 % (Gegner zielen nach)

## 0.11.0 – 12.12.2026
Upgrades & Meta-Fortschritt:
- **Kartenwahl nach jeder Welle:** 3 Karten fliegen verdeckt herein (Rückseite in Seltenheitsfarbe),
  werden nacheinander aufgedeckt (episch: lila Blitz, legendär: Zittern, Lichtstrahlen, goldener Flash),
  Wahl per Fadenkreuz-Klick oder 1/2/3, „Neu ziehen“ per Button oder R. Gewählte Karte fliegt in die
  Upgrade-Leiste unten links. Spiel steht während der Wahl
- **Alle 5 Wellen eine Kiste** mit mindestens einer epischen Karte (sonst +25 Chips)
- **23 Karten** in 4 Seltenheiten mit Stufen I–III, 2 verfluchte Karten, Set-Bonus „Precision Build“
- **Chips & Werkstatt:** Chips für Kills, Krits und Wellen; Werkstatt im Menü mit Start-Herzen, Magazin,
  Neu ziehen, Glück, Startkarte und Freischalten neuer Karten. Start bewusst schwer: 3 Herzen
- **Balancing:** Gegner haben ab Welle 6 mehr Lebenspunkte
- Pause zeigt aktive Upgrades, Auswertung zeigt Upgrades und verdiente Chips

## 0.10.0 – 12.12.2026
Stationen & Ausweichen:
- **Neue Steuerung:** S halten = Deckung, A / W / D = Position links / Mitte / rechts,
  R = Nachladen (nur noch per R, auch ungedeckt, 0,85 s ohne Schuss). Rechtsklick entfernt,
  Leertaste bleibt als Alternative für Deckung
- **Positionswechsel:** Kamera gleitet zur Position und ist dabei automatisch geduckt; Kugeln zielen auf
  die Position beim Abschuss → wer rechtzeitig wechselt, wird verfehlt („AUSGEWICHEN!“)
- **Stationen:** nach jeder Welle Kamerafahrt (Überflug, 2,6 s) zu einem neuen, zufälligen Abschnitt mit
  eigener Kistenanordnung, Säulen, Seitengebäuden und Neonfarbe (5 Themen). Station 1 bleibt klassisch
  (Reaktionstest unverändert vergleichbar)
- Nachladen: Ring füllt sich, Waffe kippt weg, Hinweis „R = NACHLADEN“ am Fadenkreuz

## 0.9.0 – 12.12.2026
Treffer-Feedback & Übersicht:
- **Munitionsanzeige:** Ring ums Fadenkreuz (ein Segment pro Schuss, letzte 3 rot, letzter blinkt),
  „NACHLADEN ▼“ direkt am Fadenkreuz, Display auf der Waffe (cyan → rot, leer blinkt „00“),
  Leuchtstreifen der Waffe wird rot, heller Unterton bei den letzten 3 Schüssen, Zahl „5 / 8“ unten rechts
- **Kritische Treffer:** rote Schwachstellen, pro Roboter Auge, Brustkern oder Energiezelle
  (nicht-kritisches Auge dann bernstein); Drohne: Licht, Läufer: Visier. Auge mit unsichtbarer,
  großzügigerer Trefferzone
- **Krit-Serie:** Ping mit steigender Tonhöhe pro Krit, Zähler „CRIT ×n“ am Fadenkreuz,
  Einblendungen SHARP (3), LETHAL (5), FLAWLESS (8) mit Sting, Bonus +10 % pro Stufe (max. +50 %);
  Körpertreffer oder Fehlschuss beendet die Serie
- **Mehrfach-Kills:** DOUBLE / TRIPLE / QUADRUPLE bei Kills innerhalb von 0,6 s, eigener Sound, Bonuspunkte
- Auswertung und Verlauf: Krit-Quote, längste Krit-Serie, Multi-Kills (ersetzt „Kopftreffer“)

## 0.8.0 – 12.12.2026
- Prozedurale Synthwave-Musik (WebAudio): Bass, Arpeggio mit Echo, Pad, Drums, zweites Lead
- Dynamik: Menü ruhig (100 BPM), Spiel 110 + 3 BPM pro Welle (max. 150), Ebenen ab Welle 2/3/5,
  Wellenpause mit Filter-Sweep ohne Drums, Pause leise/gefiltert, Game Over blendet aus
- Musik-Lautstärkeregler (Menü + Pause, gespeichert), Taste N = Musik an/aus, M = alles stumm
- Pause friert den AudioContext nicht mehr ein; Lade-Töne werden angehalten und fortgesetzt

## 0.7.0 – 12.12.2026
Mehr Tempo im Wellenmodus (Feedback: „zu langsam, passiert zu wenig“):
- Neue Ziele, die nicht schießen: **Läufer** (Spinnenroboter quer durchs Bild) und
  **Pop-up-Ziele** (heller Roboter mit cyan Auge, ca. 1 s sichtbar, Reaktion wird gemessen)
- Roboter gleiten ab Welle 2 seitlich, ab Welle 3 „spähen“ manche nur mit dem Kopf über die Kiste
- Entkommene Gegner brechen die Combo (Aussitzen in Deckung lohnt sich nicht mehr)
- Kürzere Wellenpausen (1,6 s), schnellere Spawns, Welle startet nach 0,8 s
- Gemessen mit Auto-Aim-Bot (60 s): ca. 90 statt 33 Ziele/min
- Punkte sind nicht mehr direkt mit älteren Highscores vergleichbar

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
