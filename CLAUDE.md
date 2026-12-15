# Reflex Arena – Projektkontext für Claude Code

## Ziel
Arcade-Aim-Trainer im Stil klassischer Lightgun-Shooter (Time Crisis, Virtua Cop).
Trainiert **Reaktionszeit** und **Hand-Auge-Koordination**, soll dabei Spaß machen.
Der Spieler bewegt sich nicht, kann aber in Deckung gehen.

- Zielplattformen: **Mac und Windows** (Browser). Smartphone vorerst nicht vorgesehen,
  weil Touch-Zielen nicht auf Maus-Aim übertragbar ist.
- Kommunikation mit Fabian: Deutsch, direkt und knapp.
- **Spieltexte ausschließlich Englisch** (seit v0.32, Wunsch Fabian). Code-Kommentare, CLAUDE.md, CHANGELOG, README bleiben deutsch.
- Arbeitsweise: **git** nutzen, kleine, sinnvolle Commits mit deutschen Commit-Messages.
- Größere Features auf eigenem Branch (`feature/...`), Merge nach `main` erst nach Fabians OK
  (`main` wird sofort auf GitHub Pages veröffentlicht). Getestet wird inzwischen oft direkt online
  nach dem Merge (noch kaum externe Spieler, Stand 12.12.2026).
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
- Mehr Tempo (v0.7): Kanonenfutter (Läufer, Pop-up-Ziele), bewegte/spähende Roboter, Combo-Bruch bei Entkommen
- Prozedurale Synthwave-Musik (v0.8), Taste N, Musik-Regler
- Treffer-Feedback (v0.9): Munitionsring/Waffen-Display, kritische Treffer, Krit-Serien, Mehrfach-Kills
- Stationen & Ausweichen (v0.10): A/W/D-Positionen, S Deckung, R Nachladen, Kamerafahrt zu zufälligen Stationen
- Upgrades & Meta (v0.11): Kartenwahl 1 aus 3, Kiste alle 5 Wellen, 23 Karten, Chips, Werkstatt, Start mit 3 Herzen
- Ausweichen (v0.12): 5 Positionen (A/D), Zielerfassung mit Laser + Reaktionszeit, Feuerabstand, Auto-Nachladen
- Ansager & Feedback 2.0 (v0.20): Prioritäten, Combo-/Reaktions-Meilensteine, Countdown, Ordner für eigene Aufnahmen
- Boss Hive (v0.21): Welle 10, Triebwerke → Kern, Kamikaze-Beschwörung
- Sound 2.0 (v0.22): CC0-Samples, eigener Klang pro Angriffsart, Kompressor + Hall
- Waffen 1 (v0.23): Gewehr + Schrotflinte (Werkstatt), Q/Mausrad, Feuerrate, Bloom, Rückstoß, Reichweite
- Energiewaffen (v0.24): Loadout 2 Slots, Impulsgewehr (Salve), Plasma-Sturmgewehr (Hitze)
- Waffen 3 (v0.25): Schwerer Blaster, Railgun, Granaten (rechte Maustaste), Waffenkammer nach jedem Sektor
- Übersicht (v0.26): Werkstatt-Tabs, Loadout-Karten, Handbuch (Anleitung + Enzyklopädie + Waffen), Pistole 0,8 Schaden
- Karten 2.0 (v0.27): Waffen-Mods pro Waffe (Zielwahl, max. 3, sichtbar), Spieler-Karten, waffenspezifische Karten, 4 Sets
- Neue Gegner (v0.28): Flammenwerfer-Bot (L16, Positionswechsel), Tesla-Spule (L21, Ducken)
- Waffen-Upgrades 2.0 (v0.29): Loot in 5 Stufen, 6 Kategorien, dauerhaftes Inventar, Spezialmunition, Fundglück
- Schmiede (v0.30): Einbauen/Ausbauen, Fusion 2:1 + Chips, Zerlegen in Fragmente, Fragment-Shop
- Menü & Werkstatt (v0.31): Startbildschirm Arcade/Aim Trainer, Arcade-Einsatzvorbereitung, Shop vs. Werkstatt
- English & Mods (v0.32): Spiel auf Englisch, Workshop-Reiter Weapons/Mods, Shop › Mods, Balancing-Fix
- Health, Armor & Shield (v0.33): 100 HP, Energy Shield (Ladungen), Combat Suit (Platten), Versorgung nach Wellen, Karten/Perks entfernt
- Granaten 2.0 (v0.34): Airburst (in der Luft abschießen), Frag tödlich im Kern, EMP +50 % Schaden/Absturz, große Effekte
- Versionsanzeige + Update-Check/Auto-Reload (aktuell **v0.34.0**, Details in `CHANGELOG.md`)

## Hosting / GitHub
- Repo: https://github.com/w0nZ/reflexarena (öffentlich), Branch `main`
- GitHub Pages aus `main` / Root: https://w0nz.github.io/reflexarena-prototype/ (`.nojekyll` vorhanden)
- Pages cached ca. 10 min → der eingebaute Update-Check lädt neue Versionen im Menü automatisch
- Commits mit noreply-Adresse (repo-lokale git-Config), keine private E-Mail verwenden
- Nach jedem Versions-Commit: `git push && git push --tags`

## Dateien
- `index.html` – das komplette Spiel (HTML, CSS, JS in einer Datei, ~800 Zeilen)
- `vendor/three.min.js` – Three.js r128 (lokale Kopie)
- `README.md` – Kurzbeschreibung, Steuerung, Teststart
- `CHANGELOG.md` – Versionen
- `audio/sfx/` – CC0-Sound-Samples + `bank.js` (gebaut von `tools/sfx_build.py`), Quellen/Lizenz in `audio/sfx/README.md`
- `tests/update_test.py` – Update-Check über lokalen HTTP-Server (neue Version simuliert)
- `audio/ann/` – eigene Ansager-Aufnahmen (`README.md` = Liste, `manifest.js` erzeugt von `tools/ann_manifest.py`)
- `tests/smoke_test.py` – Menü, Wellen, Pause, Reaktionstest per Auto-Aim; CDN geblockt; Screenshots in `tests/shots/`
- `.gitignore` – ignoriert `node_modules/`, `tests/shots/`, `.DS_Store`

## Technik
- **Three.js r128** aus `vendor/`, Fallback CDN (`cdnjs.cloudflare.com`), kein Build-Schritt
- Schriften: Russo One + Inter (Google Fonts)
- Sound: CC0-Samples (`audio/sfx/`, gebündelt in `bank.js`) + WebAudio-Synthese; Ansager als MP3 (`audio/ann/`)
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
- `localStorage`: `reflexArenaMeta` (Upgrades/Werkstatt, siehe unten), `reflexArenaBest` (`score`, `rt` = beste Ø Wellen, `rtTest` = Rekord Reaktionstest),
  `reflexArenaSens`, `reflexArenaMusic`, `reflexArenaHistory` (Array, max. 300 Runden:
  `{d, m:'waves'|'reaction', avg, med, best, n, acc, score, wave, crit, cs}`)
- Update-Check: nur über http(s). Lädt `index.html?nocache=…` mit `cache:'no-store'`, liest `VERSION` per Regex.
  Neue Version → im Menü `location.replace(...?v=<neu>)`, in Pause/Ergebnis Hinweis `#upd`, im Spiel nichts.
  Prüft 3 s nach Start, jede Minute und bei Tab-Rückkehr.
- Test-Hook: `index.html?test` setzt `window.__ra` (`info()`, `targets()` mit Bildschirmkoordinaten,
  `station()`, `skipWave()`, `ammoUI()`, `music()`, `onKill()` u. a.)

### Code-Aufbau in `index.html` (Abschnitte im Script)
Renderer/Szene → Audio (`sfx`) → Musik (`music`) → Zustand + Schwierigkeit (`D`) → Gegner (spawn/build) →
Effekte (Partikel, Tracer, schwebender Text) → HUD → Schießen/Treffer → Gegner-Update →
Wellen → Kamera/Loop → Ablauf (Start, Pause, Game Over, Statistik-Bildschirm) → Eingaben

### Granaten 2.0 (v0.34)
- `GRENADES` (frag r 3,5 / emp r 6, stun 3,5 / mortar r 3,5), `G_PER_WAVE` 1, `gMax()` 2, `G_KILLS` 15.
- Airburst: `grenadeAt(x,y)` prüft im `fireShot` (erste Kugel) den Bildschirmabstand zu fliegenden Granaten (fx `g`, ≥ 26 px) →
  `detonate(type,pos,true)` (+50 % Radius, +150, `stats.air`). `updGrenade` ignoriert Granaten mit `life ≤ 0`.
- `detonate`: EMP → `empFx`, `stunEnemy`, Drohnen `e.crash` (Absturz in `updStun`, dann tödlicher `bonusHit`), Kamikaze sofort
  `bonusHit(…,99)`. Frag/Mörser → `fragFx` + `fragHit(e,c,k)` (k = Abstand/Radius; < 0,6 tödlich, sonst 60 % `maxHp`, Boss 8/5).
  `hitEnemy` multipliziert bei `e.stun > 0` mit 1,5.
- Effekte: `fireball` (fx `fb`), `groundRing` (flacher fx `r`), `scorch` (fx `sc`), Geometrien `G.fball`, `G.disc`.
- Shop-Supply `gren` (15 ◆). Test-Hooks `__ra.setGren(n)`, `__ra.gpos()` (Bildschirmpunkt der fliegenden Granate).

### Health, Armor & Shield (v0.33)
- `lives` ist jetzt **HP** (0…100, Overheal bis `OVERHEAL` 125), `maxLives = MAX_HP`. Herz-Logik entfernt (Second Chance,
  Medkit, Glass Cannon …). `heal(n)` heilt (max. 100, bestehender Overheal bleibt).
- `playerHit(force, dmg)`: 1) `shield` (Ladungen) > 0 → ganzer Treffer geblockt · 2) Volltreffer-Chance `SUIT.crit[L]` ×1,5 ·
  3) `plates` > 0 → `SUIT.cut[L]` abziehen, Platte weg · 4) Rest von HP. `force` (Friendly Fire) ignoriert Gear. `shieldT`
  wird bei jedem Treffer zurückgesetzt; Nachladen in `update` (aktive Welle) nach `ESHIELD.recharge[L]`.
- Schaden `DMG` (robot 25, scout 15, drone 15, boss 12, kamikaze 40, flame 35, tesla 30, friendly 20) × `dmgScale()` (+1 %/Level);
  Gegner tragen `e.dmg`, Projektile `f.dmg`.
- Gear: `meta.gear = {suit, shield}` (1–5), Tabellen `SUIT` (plates, cut, crit, cost) und `ESHIELD` (charges, recharge, cost),
  Shop-Reiter `gear` (`renderGearShop`, Werte-Tabelle). Arcade zeigt eine Gear-Karte (Klick → Shop › Gear).
- Nach der Welle: `drawHand` = 2× `makeLoot` + `supplyCard(kind, rollTier)`; `SUPPLY` (health, armor, shield), `applySupply(c)`.
- `CARDS = []`, `meta.up` wird auf 0 gesetzt (Perks entfernt). Einmalige Erstattung beim Laden (`meta.refund`, Hinweis `meta.refundNew`).
- v0.33.1: Granate = Slot 3 (`gHeld`, `equipSlot(w|'G')`, `canGren()`); Aktionen `slot1–3` (Digit1–3, Gruppe play – kollidiert
  nicht mit `card1–3` in Gruppe pick), Q/Mausrad zyklisch inkl. Granate, Linksklick wirft bei `gHeld`, danach zurück zur Waffe.
  `grenade` = Schnellwurf G, `reload` = R + Mouse2 (Migration alter Belegung über Marker `v331` in `reflexArenaKeys`).
  Modell `gHand` in `gun`. Handbuch-Anleitung = Boxen `.hbox` (Array `B` in `refreshKeyTexts`). Test-Hooks `__ra.keys()`, `__ra.wst()`, `__ra.setAmmo(n)`.
- v0.33.2: Waffenkammer `#armory` = `renderArmory()` (`#arStatus`, Slot-Karten über gemeinsames `renderSlots(cs, sp, rerender, gearClick)`
  wie `renderArcade`, Knöpfe `#arForge`/`#arShop`/`#arGo`). `openShop(from, tab)`/`openForge(from)` mit `shopFrom`/`forgeFrom`
  = menu|armory (Rücksprung, `stats-open` blendet das HUD samt Waffenkammer aus). Run-Chips: `bankChips()` beim Öffnen der
  Waffenkammer (`chipsBanked`), `awardChips` schreibt nur den Rest gut. Shop-Reiter `supply` (`SUP_SHOP`, `renderSupplyShop`,
  nur bei `shopFrom==='armory'`). Gear-Kauf im Run füllt neue Kapazität (`recalcRun` + Differenz).
- HUD `#lives`: `.hpBar` + Zahl, `.gRow` mit SHIELD ◆/◇ und ARMOR ▰/▱. Test-Hooks `__ra.gear()`, `__ra.setGear(shield, plates, hp)`,
  `__ra.heal(n)`, `__ra.setHand(['sup:health:1', …])`.

### English & Mods (v0.32)
- Alle sichtbaren Texte englisch (Datum `en-GB`, Zahlen `en-US`). Neue Texte immer englisch schreiben.
- Workshop `#forge`: Reiter `.ftab`/`.fpane` (`fgTab` = weapons|mods). Weapons: `renderWeaponsTab()` – Lager nur Mods mit
  `fits(it,fgW)`, Knöpfe Install/Move here, Slot-Filter `fgCat`, Remove am Slot. Mods: `renderModList()` – Filter-Dropdowns
  `#mfWeapon`, `#mfSlot`, `#mfTier`, Checkbox `#mfComb` (`fillSel`), Stapel je Typ+Stufe `.modCard` (`.used` = alle verbaut),
  Combine (`fuse` mit freiem Exemplar, sonst verbautem), Salvage (nur freie).
- Shop-Reiter `parts` = „Mods“: `renderFragShop()` gruppiert nach `UCAT`, `owned ×n`, Kauf `buyFrag` → `#shopMsg` mit Knopf zum Workshop.
- **Achtung beim Ändern von Waffendaten:** In den `WEAPONS`-Zeilen steht `r:{dmg:…}` (Balken) **vor** dem echten `dmg:`.
  Ersetzungen per Regex auf `,dmg:` (nicht `{dmg:`) beschränken – in v0.31.1 ging das schief.

### Menü & Werkstatt (v0.31)
- Startbildschirm `#menu`: `#openArcade`, `#openAim`, Navigation `#openShop`, `#openForge`, `#openBest`, `#openStats`, `#openSettings`.
  Testmodus-Panel bleibt im Menü (nur `?dev`).
- Arcade `#arcade`: `renderArcade()` – Sektor-Karten `.secCard` (`arcSector`, gesperrt ab `meta.sectorMax+1`, Texte `SECTOR_INFO`,
  Boss aus `BOSSES`), Slot-Karten `.slotCard` (`slotOpen` = s1/s2/g → Auswahl `#slotPick` mit `gearCard`), `#start` startet.
  `startGame` nimmt `arcSector` statt der alten Auswahlliste. `renderLoadout`/`renderSectorSel` rendern nur noch die Arcade-Seite.
- Aim Trainer `#aim`: `#startRT`, Rekord `#aimBest`, Platzhalter-Karten.
- Shop `#shop`: Reiter weapons, gren, cards, ups („Verbesserungen“), parts (`renderFragShop`, `#shopMsg`).
- Werkstatt `#forge`: `renderForge()` mit `fgW` (Waffe), `fgCat` (Platz-Filter); Spalten `#fgWeapons`, `#fgCenter` (Vorschau +
  `.fgSlot`), `#fgStore` (Filter-Chips, Stapel `.fgItem` nach Typ+Stufe). Aktionen wie v0.30 (`equipTo` prüft `fits`).
- Tests: Start über `#openArcade` → `#start` bzw. `#openAim` → `#startRT`.
- v0.31.1: Werkstatt-Lager = alle Items außer denen der gewählten Waffe (verbaute einzeln mit „Hierher umbauen“, freie gestapelt).
  Kein Startpaket mehr (`startPicks = 0`). Spinne: `addSpiderLegs(g)` (8 Beine, `userData.ph` für Dreibein-Gang).
  Mörser ohne direkten Gegner-Treffer: landet beim ersten Gegner mit ≤ 1,8 m seitlichem Abstand zur Ziellinie, sonst 2,5 m hinter dem Hindernis.
  Waffen-Namen englisch (eigene, an Destiny/Halo angelehnt). Balancing-Messung immer auch ab Level 26 (`START=26` im Bot):
  bei Level 6–8 haben Gegner 1–2 HP, dort gewinnt nur die Feuerrate.

### Schmiede (v0.30)
- Werkstatt-Reiter `gear` = „Schmiede“: `renderForge()` (aus `renderShop`) baut Waffen × 6 Plätze (`slotEl`, Buttons `.gslot`),
  Lager (sortiert nach Kategorie/Typ/Stufe, Markierung „⚡ Fusion“) und Fragment-Shop `#fragShop`; Detailfeld `#forgeSel` (sticky).
- Auswahl `forgeSel` = `{u}` (Teil) oder `{w,cat}` (leerer Platz → passende Lager-Teile). Aktionen: `equipTo(u,w)` (verschiebt
  auch zwischen Waffen), `unequip(u)`, `fuse(u)` (Partner = gleicher Typ+Stufe, bevorzugt aus dem Lager; Kosten `FUSE_COST`,
  Ergebnis behält den Einbauplatz), `salvage(u)` (nur Lager, `SALVAGE` Fragmente), `buyFrag(t)` (`FRAG_BUY` 6).
- `meta.frags` (Testmodus: Fragmente unbegrenzt über `canFrag`). Helfer `itemOf`, `whereEq`, `fits`, `fusePartner`.
- Test-Hooks `__ra.forge.{fuse,salvage,buyFrag,equipTo,unequip,sel}`, `__ra.frags()`.

### Waffen-Upgrades 2.0 (v0.29)
- Daten: `TIERS` (5 Stufen, Farben), `UCAT` (ammo, sight, barrel, gen, chip, cell), `UPG` (17 Typen: `cat`, `name`, `ic`, `col`
  bei Munition, `wpn` = nur für diese Waffe, `d(tier)`). Dauerhaft: `meta.items` = `[{u, t, tier}]`, `meta.equip[w][cat] = u`,
  `meta.uid`. Lager = Items ohne Einbau.
- Wirkung: `eqItem(w,cat)` (nur Wellenmodus), `uT(w,id)` (0 oder Stufe 1–5), `tv(w,id,[Werte je Stufe],Standard)`. Eingebaut in
  `magFor`, `reloadTime`, `heatMul`/`coolMul`, `falloff` (Reichweite), Feuerrate/Salve/Railgun-Ladung in `shoot`/`updRail`,
  Streuung (`lz`), Schaden (`power`), Krit (`crit`), Schrot (`pellets`), Recycler/Vampir in `onCritHit`.
- Spezialmunition: `wShot[w]` = Schuss im Magazin (Reset beim Nachladen/Waffenkammer), `isSpecial(w,k)`; Effekt nach dem
  Haupttreffer in `ammoFx(am,e,h,f)` (explosive → `blast`, lightning → `bonusHit` + Mythisch-Lähmung, ricochet, vampire →
  `vampHeal`), Durchschlag über `n` bzw. Mythisch `pCover`. Ring: Segmente `.sp` in Munitionsfarbe (`updAmmoUI`).
- Loot: `drawHand` mischt `makeLoot()` (60 %) und Spieler-Karten; `lootCard(item)` = Pseudo-Karte (`loot:true`, `r`=min(3,tier)
  für Aufdeck-Effekte, Mythisch `.myth`). `rollTier(chest)`: Basis nach Sektor (Episch ab S2, Legendär ab S4, Mythisch nur Kiste
  ab S6), × (1 + `lootLuck` + 0,15·Werkstatt-Glück). `calcLootLuck()` in `waveCleared` aus Wellen-Snapshot `ws0`; `lootInfo`
  im Loot-Titel. Wahl → `openTargets` (Waffen + „Einlagern“, Taste 1–3) → `chooseTarget` → `addItem(item, w|null)`.
- Sichtbar: `updModVisuals(w)` setzt je Kategorie eine Box an `UVIS`-Platz (Farbe = Stufe, Munition = `col`).
- **Achtung Lade-Reihenfolge:** `meta` wird vor `UPG` geladen → dort nur grob filtern, die Typprüfung `UPG[x.t]` erst nach der
  Definition (Fix v0.29.1; vorher gingen Items beim Neuladen verloren). Neue Daten-Tabellen, die `meta` beim Laden braucht,
  vor `let meta=…` definieren.
- Werkstatt-Reiter „Ausrüstung“ (`#gearList`): Waffen × 6 Plätze + Lager (nur Ansicht; Umbauen/Fusion in v0.30).
- `SETS = []` (Element-Kombos in v0.31). Test-Hooks `__ra.loot()`, `__ra.giveItem(t,tier,w)`, `__ra.rollTier(chest)`,
  `__ra.setHand(['loot:typ:stufe', …])`.
- Gemessene Verteilung (normal / Kiste): L1 76 % Std, 24 % Selten / Kiste 87 % Episch, 13 % Legendär; L26 56/29/12/3 %,
  Kiste mit ca. 12 % Mythisch.

### Flammenwerfer-Bot & Tesla-Spule (v0.28)
- Flammenwerfer = Roboter-Variante `spawnRobot({pyro:true})` (`e.pyro`, Material `M.pyro`, Schwachstelle `tank`, Düse am rechten Arm).
  `D.pyroChance()` ab L16 im Wellen-Spawner. Laden ohne Laser: `pyroWarn(e,x)` = Bodenstreifen (`G.warnStrip`, folgt `camX` mit
  1,2 m/s), dann Zustand `spray` (`updSpray`, 1,4 s): `e.flameX` schwenkt ab 0,5 s mit 0,6 m/s nach, Treffer einmal pro Strahl bei
  |camX − flameX| < 0,75 (Ducken egal), sonst „AUSGEWICHEN“. Partikel fx `k:'q'` (ohne Schwerkraft, enden 3,2 m vor der Kamera).
  `endSpray(e)` räumt Ton/Streifen auf (auch in `removeEnemy`, EMP).
- Tesla = eigener Typ `tesla` (`spawnTesla`/`updTesla`, Modell `buildTesla`, Maßstab 1,6, z = SZ−5…−9 neben einer Kiste), zählt in
  `hostiles()`. Zustände rise → cool (1,1 s) → charge (`D.teslaTele()` 1,9 → 1,0 s, Knistern + Bögen) → Blitz (`canFire`):
  Treffer wenn `duckT < 0,55`. Nach 3 Blitzen `sink` → `escaped`. Kill: Entladung `bonusHit` auf 2 Gegner im Umkreis 6 m.
  Spawner `teslaT` ab L21 (`D.teslaInterval`, `D.maxTesla` 1, ab L36 2).
- Sounds `sfx.ignite`, `sfx.flame` (Schleife), `sfx.thunder`, `crackle`. Ansagen `newenemy_pyro`, `newenemy_tesla`.
- Test-Hook `__ra.dbg()` (Typ, Zustand, Ladung, flameX, strikes aller Gegner).

### Karten 2.0 (v0.27) – Waffen-Mods seit v0.29 durch Loot ersetzt
- `CARDS[].t` = `'mod'` (Waffen-Mod) oder `'player'`; `wpn` = nur für diese Waffe (automatisch zugeordnet, frei sobald gekauft,
  in `START_UNLOCKED`). Neue Karten: ioncrit, burst4 (max 2), heatsink, overload, scope, capacitor; `scatter` hat jetzt `wpn:'shotgun'`.
- Stufen: `wMods[waffe][karte]`; `L(id)` liefert bei Mods die Stufe der **aktuellen** Waffe, sonst `ups[id]`. `Lw(w,id)` gezielt,
  `anyL(id)` = höchste Stufe (für Sets). `ups[id]` bei Mods = höchste Stufe (Anzeige/Verlauf). `magFor(w)`, `heatMul`, `coolMul`
  nutzen `Lw` der jeweiligen Waffe.
- `canMod(w,c)`: passende Waffe, Stufe < `cardMax`, max. `MOD_SLOTS` (3) verschiedene Mods. `modTargets(c)`; `drawHand` bietet Mods
  nur an, wenn eine getragene Waffe sie aufnehmen kann. `applyCard(id,silent,w)` (ohne `w`: passende/erste Waffe).
- Kartenwahl: Mod mit 2 möglichen Zielen → `openTargets(i)` ersetzt die Karten durch Waffenkarten (`.ptarget`), `chooseTarget(k)`
  (Taste 1/2 oder Fadenkreuz-Klick über `pickClick`). `pickTargets` sperrt „Neu ziehen“.
- Sichtbar: `updModVisuals(w)` hängt bis zu 3 leuchtende Boxen (`MOD_VIS` Farbe/Größe) an `wModels[w]` (Gruppe `userData.mods`).
  Waffenleiste `#wpn` zeigt Mod-Symbole, `renderUpbar` nur Spieler-Karten + ★ für aktive Sets, Pause-Liste gegliedert.
- Sets `SETS` (precision, adrenaline, bastion, breach; je `cards`, `d`, `ann`), `checkSets()` nach jeder Karte, `setOn[id]`.
  Effekte: precision → `M.weak` heller (`setActive`), adrenaline → `rof·0,85` in `shoot`, bastion → `shield+1` pro Welle und
  `invuln` 1,2 s, breach → `blast`-/Granatenradius ×1,3 und `gMax()` 4. Ansagen `adrenaline`, `bastion`, `breach`.
- Test-Hooks: `__ra.mods()` (wMods, setOn, targets, vis), `__ra.setHand(ids)`, `__ra.chooseTarget(k)`.

### Übersicht (v0.26)
- `WEAPONS[w]` zusätzlich `r` (Werte 1–5: dmg, rate, range, acc, mag), `pro`, `con`, `train`. `gearCard(kind,id,buy)` baut die
  Waffen-/Granatenkarte (Werkstatt mit Kauf, Handbuch ohne); Vorschau über `previewImg('w:'+id)` (Klon aus `wModels`) bzw. `'g:'+id`.
- Werkstatt: Reiter `.wtab`/`.wpane` (weapons, gren, ups, cards), Grids `#shopWeapons`, `#shopGren`, `#shopGrid`, `#cardGrid`
  (Karten mit Seltenheits-Überschriften `.rhead`).
- Loadout: `renderPicker(box)` (Karten `.lcard`, schreibt direkt `meta.loadout`/`meta.grenade`) in `#lpick` (Menü,
  `renderLoadout`) und `#arPick` (Waffenkammer). Keine `<select>` mehr. Test-Hook `__ra.setLoadout(a,b,g)`.
- Handbuch = `#bestiary` mit Reitern `.htab` (`hbTab`: help, enemy, boss, special, weapons, gren); Anleitung `#helpRules`
  (Zeilen in `refreshKeyTexts`, Typ `'h'` = Zwischenüberschrift). Einstellungen ohne Anleitung. `.bgrid`/`.ggrid` mit
  `grid-auto-rows:1fr` → alle Karten gleich hoch.

### Railgun, Granaten, Waffenkammer (v0.25)
- `WEAPONS.hand` (`critX:3` → `dmgFor` nutzt `o.critX`), `WEAPONS.rail` (`charge` = Ladezeit, `pierce:99`, `pierceCover`:
  Treffer ohne Deckung/`shield`/`hull`). Railgun: `shoot()` startet `railT`, `updRail` feuert beim Loslassen mit `railMul` 0,3–1
  (Schaden und Streuung), `railHum()` = eigenes Lade-Summen, Spulen `wModels.rail.userData.coil`, Ladekreis über `#bloom`.
- Granaten: `GRENADES` (frag/emp/mortar: `t` Flugzeit, `arc`, `r`, `mul`/`stun`, `cost`), `meta.grenades`/`meta.grenade`,
  `ownedG()`, `gType()`. `throwGrenade()` (Aktion `grenade`: Mouse2/G) → fx `k:'g'` → `updGrenade` → `detonate(type,pos)`.
  Mörser zielt auf den ersten **Gegner** der Ziellinie (auch hinter Kisten) und trifft per `hitEnemy` auch verdeckte Roboter
  (Fläche in x/z). EMP: `stunEnemy(e,s)` (Ladung/Laser/Ton zurücksetzen), `e.stun` → `updStun` statt normalem Update
  (Schild senkt sich, Drohnen sacken ab). Ladungen `gCharges` (2 pro Welle in `startWave`, max. `G_MAX` 3, +1 alle 10 Kills), HUD `#gren`.
- Waffenkammer: `closePick` → bei `wave % 5 === 0` und Auswahl vorhanden `openArmory()` (`waveState='armory'`, Pointer Lock
  frei, echte `<select>`), `closeArmory()` übernimmt Loadout, füllt alle Waffen, `lock()`, `startTravel()`. Esc = Weiter;
  `pointerlockchange`/`blur` pausieren in der Waffenkammer nicht.
- v0.25.1: `WEAPONS[w].slot` (1 = Einhandwaffe: pistol, hand; 2 = Gewehr: pulse, auto, rifle, shotgun, rail). `slotW(s)`,
  `carried()` = [Slot 1 (Standard pistol), Slot 2 (falls gekauft)]; `meta.loadout = [s1, s2]`. Mörser ohne Gegner auf der
  Ziellinie landet 2,5 m hinter dem getroffenen Hindernis (Linie durch die Kiste endet sonst im Boden davor).
- Gemessen (Bot, 60 s ab Level 6): Schwerer Blaster 47 Kills / 94 %, Railgun 20 Kills (volle Ladung) – Spezialwaffe für Bosse/Reihen.
- Test-Hinweis: Nach Pause → Fortsetzen ist im Testbrowser Pointer Lock aktiv → `mouse.move` wirkt relativ. In Tests danach
  `document.exitPointerLock()` aufrufen.

### Energiewaffen & Loadout (v0.24)
- `WEAPONS` jetzt: pistol (Ion-Pistole), pulse (Impulsgewehr), auto (Plasma-Sturmgewehr), rifle (Präzisionsgewehr), shotgun
  (Streu-Blaster); IDs unverändert (Spielstände). Neue Felder: `col` (Farbe für Akzente, Leuchtspur, Mündung, Leuchtstreifen),
  `burst`/`burstGap` (Salve), `auto` (halten), `heat`/`cool`/`coolDelay` (Hitze statt Magazin).
- Loadout: `meta.loadout` (max. 2), `carried()` = Loadout aus gekauften Waffen, füllt Slot 2 automatisch; Reaktionstest → nur
  Pistole. Menü `#loadoutRow` (`renderLoadout`, aufgerufen aus `renderSectorSel` und `closeShop`). Wechsel/Waffenleiste/Karten
  (`needs`) nutzen `carried()`, die Werkstatt `owned()`.
- `shoot()` = Abzug (Feuerrate, Start der Salve) → `fireShot(inBurst)` = ein Schuss. `updBurst` feuert Folgekugeln, `updHeat`
  kühlt ab und feuert bei gehaltener Maus (`mouseHeld`) automatisch. `missed()` = Fehlschuss-Folgen; Salve nur, wenn keine Kugel trifft.
  Statistik: Salve = 1 Schuss / max. 1 Treffer.
- Hitze: `heat` 0…1, `+w.heat·heatMul()` pro Schuss, Abkühlen nach `coolDelay` mit `cool·coolMul()`/s, `overheated` sperrt bis 0
  (Rate ×1,2). Anzeige `updHeatUI()` (Ring 20 Segmente = Kühlreserve, Plasmakammer `wModels.auto.userData.chamber`).
- Sounds: `sfx.shot(w)` = Sweep-Synthese je Waffe (Tabelle `E`) + Sample für die Wucht; `sfx.overheat()`, `sfx.vent()`.
- Gemessen (Bot, 60 s ab Level 6): Pistole 73 Kills, Impulsgewehr 49–54, Sturmgewehr 49 (Taste gehalten), Präzisionsgewehr 49,
  Streu-Blaster 38. Der perfekt zielende Bot bevorzugt die Pistole; Kaufwaffen sind Spezialisten (Panzer, Tracking, Distanz, Nähe).

### Waffen (v0.23, Abschnitt nach `SHOP`)
- `WEAPONS` (pistol, rifle, shotgun): `mag, reload, rof` (Mindestabstand s), `dmg`, `spread/bloom/maxBloom/cone` (Grad),
  `recover` (Grad/s), `kick` (px bei 720 px), `near/far/minF` (Schadensabfall m), `pellets`, `pierce`, `cost`. `W_ORDER`, `curW`, `W()`.
- Gekauft: `meta.weapons` (Werkstatt, Abschnitt oben in `renderShop`), `owned()` (Testmodus: alle). Magazin `magFor(w)` =
  Basis + Werkstatt + Extended Mag (`round(3·mag/8)` pro Stufe). `wAmmo[w]` merkt den Stand je Waffe, `switchWeapon(dir)`
  (Aktionen `weapon`/`weaponPrev`, 0,3 s `switchT`, bricht Nachladen ab). `reloadTime()` nutzt `WEAPONS[curW].reload`.
- `shoot()`: Feuerrate über `performance.now()`, Streuung `w.spread + bloom` (zufällig im Kreis, `degPx`), Treffpunkt
  `cy − kickY`. Danach `bloom += w.bloom` (max `maxBloom`), `kickY += kick·(0,5 + bloom/maxBloom)`. Erholung in `updCamera`:
  `bloom −= recover·dt`, `kickY *= exp(−4·dt)`. Schaden `mul = falloff(w, h.distance)·w.dmg·(Overcharge/Last Word)`.
  Schrot: Kugel 0 = Haupttreffer (kann kritten, zählt für Trefferquote), weitere = `bonusHit` im Kegel `w.cone`.
  Durchschlag = `w.pierce + L('pierce')`. Reaktionstest: keine Streuung/Rückstoß/Abfall.
- Fadenkreuz folgt dem Rückstoß (`placeCross`), Streukreis `#bloom`, Waffenleiste `#wpn` (`showWeapon`).
- Modelle `wModels` + `W_CFG` (Mündung, Display, Leuchtstreifen je Waffe). Sounds `sfx.shot(w)` (`gun`/`rifle`/`shotgun` + `rack`), `sfx.swap()`.
- Karte `scatter` heißt jetzt „Extra Pellets“ (`needs:'shotgun'` → nur im Pool, wenn gekauft; `drawHand` prüft `needs`).
- Gemessen (Bot, 350 ms Takt, 60 s ab W6): Pistole 60 Kills / 77 %, Gewehr 53 / 78 %, Schrotflinte 37–39 / 82–95 %.
- Neue Waffe ergänzen: Eintrag in `WEAPONS` + `W_ORDER`, Modell in `wModels`/`W_CFG`, Sound in `sfx.shot` + `SOURCES`.

### Sound 2.0 (v0.22, Abschnitt „Audio“)
- Signalweg: Effekte → `sfxBus` (Regler `sfxVol`) → `sfxComp` (DynamicsCompressor −14 dB, 4:1) → `master`; Hall: `revSend` →
  Faltungshall (erzeugte Impulsantwort 1,3 s) → `sfxBus`.
- Samples: `audio/sfx/<name>_<n>.mp3` (CC0, Quellen in `audio/sfx/README.md`), `tools/sfx_build.py` baut `bank.js`
  (`window.SFX_BANK`, base64; per `<script>` → klappt unter `file://`). `loadBank()` dekodiert beim ersten `initAudio`
  nach `bank[name]=[Buffer…]` (Varianten über Suffix `_n`).
- `smp(name,{vol,rate,pan,jit,rev,delay})` spielt eine zufällige Variante, `false` wenn nicht geladen → jede `sfx`-Funktion
  hat einen Synthese-Rückfall. Effekte schichten Sample + Synthese (z. B. Schuss = `gun` + Sub-Sinus + Klick).
- Angriffsarten: `atkKind(e)` → `laser` (Roboter), `laserhi` (Drohne), `laserheavy` (Hive), `bullet` (Bulwark); `plasma` (Hive-Kugel).
  `sfx.efire(kind, pan)` mit `panOf(pos)`. Große Explosionen `sfx.bigBoom(pan)`, Kills `sfx.boom(pan)`, Blitz `sfx.zap(pan)`
  (+ `crackle`), Flammenwerfer `sfx.flame(pan)` → `{stop()}` (Dauerschleife, für den Flammenwerfer-Bot).
- Pegel gemessen (Spitze/RMS über 0,9 s, Musik aus): Schuss −11/−34 dB, Gegnerlaser −11…−13, Explosion −8/−30, Treffer −16/−42.
  Neue Effekte immer gegen den Schuss einpegeln (Messskript: Analyser am `master`, `__ra.audio()` liefert `master`, `sfx2`, `bank`).
- Testmodus: `#devSounds` (Sound-Test-Knöpfe). Test-Hook `__ra.sfxBank()` = `{loaded, played}` (Zähler pro Sample).
- Neue Waffen (v0.23/24): je Waffe eigenen Sample-Namen in `SOURCES` (`tools/sfx_build.py`) ergänzen, Schichtung wie `sfx.shot`.

### Musik (`music`, Abschnitt nach `sfx`)
- Komplett WebAudio, keine Dateien. API: `start()`, `stop()`, `setMood('menu'|'game'|'pause'|'over')`,
  `setIntensity(wave)`, `setBreak(bool)`, `setVolume(0..1)`, `setOn(bool)`, `info()`.
- Signalweg: Instrumente → `mix` (+ Delay-Send, punktierte Achtel, Feedback 0,38) → `moodGain` → `filt`
  (Lowpass für Pause/Sweeps) → `volGain` (Regler × `VOL_SCALE` 0,55, Taste N) → `master` (Taste M).
  Effekte laufen über `sfxBus` → `master`.
- Lookahead-Scheduler: `setInterval` 25 ms plant 100 ms im Voraus auf `AC.currentTime`; Tempo wird nur
  bei Schritt % 16 = 0 übernommen. Nach Hängern rastet `next` neu ein statt nachzuholen.
- Loop: 8 Takte A-Moll `Am F C G Am F Dm E`, 16tel-Raster. Pad (2 verstimmte Sägezähne pro Akkordton,
  Attack 0,6 s), Arpeggio (Square, 16tel, im Menü Achtel), Bass (Säge + Lowpass-Hüllkurve, Achtel mit
  Oktavsprüngen), Kick/Snare/Hi-Hats aus Sinus bzw. gefiltertem Rauschen.
- Dynamik: Menü 100 BPM ohne Bass/Drums; Spiel `min(150, 110+3*(wave-1))` BPM; ab Welle 2 Hi-Hats auf
  16tel, ab 3 offene Hi-Hats, ab 5 zweites Lead (Säge). Wellenpause: Drums aus, Filter 1 kHz, beim
  Wellenstart Sweep hoch (1,1 s). Pause: 40 % Lautstärke, Filter 700 Hz. Game Over: ausblenden, Scheduler
  stoppt nach 3 s. Reaktionstest nutzt die Spielmusik in Welle-1-Besetzung.
- Jede Note = Einweg-Oszillator mit `onended`-Disconnect. Gemessen: 12–22 aktive Quellen, stabil.
- Lautstärke gemessen (RMS, Regler 60 %): Musik ≈ 67 % der Effekt-Spitzen beim Schießen.
- Start erst nach erster Nutzeraktion (`audioGesture`); verborgener Tab → `AC.suspend()`.
- Pause suspendiert den AudioContext nicht mehr; Lade-Töne: `pauseChargeTones()`/`resumeChargeTones()`
  (`chargeTone(T, pan, from)` setzt Tonhöhe ab geladenem Anteil fort).
- `localStorage`: `reflexArenaMusic` = `{vol, on}`.

### Upgrades & Meta (v0.11, Abschnitt „Upgrades“ vor „Schießen“)
- Upgrade-Karten im DOM haben die Klasse `.pcard` (nicht `.card` – die gehört zu den Statistik-Boxen).
- `CARDS` (23, Felder `id,name,r,ic,d(level),crit?,cursed?,max?`), `RARITY` (Farbe, Grundgewicht), `L(id)` = Stufe im Run.
- Ablauf: `waveCleared → break (1,2 s) → openPick() → [Kiste bei wave%5===0] → dealHand/renderPick →
  choosePick → closePick → startTravel`. `waveState='pick'` friert Spawns ein, Reste der Welle werden entfernt.
- Karten werden per virtuellem Fadenkreuz gewählt (`pickTarget()` = `elementFromPoint(cx,cy)`, funktioniert mit
  Pointer Lock), Tasten 1/2/3, R = `rerollPick`. Aufdecken zeitversetzt (`pickTimers`), legendär mit `.shake`, `.rays`, `flashScreen`.
- Seltenheit: `rarityWeights()` verschiebt mit Welle und Werkstatt-Glück; `drawHand(chest)` zieht 3 verschiedene
  freigeschaltete Karten unter Max-Stufe; Kiste erzwingt Slot 1 episch/legendär (sonst +25 Chips).
- Effekte: Schaden `dmgFor(crit,o)` (Krit 2, Körper 1+Armor Piercer, Glass ×2, `o.mul` für Overcharge ×2 /
  Last Word ×3). `hitEnemy(e,part,point,{bonus,mul})` – Bonus-Treffer (Ricochet, Chain, Durchschlag, Schrot,
  Explosion, Deflect) zählen nicht für Trefferquote/Krit-Serie und lösen keine Kettenreaktion aus.
  `onCritHit` (Recycler, Vampire, Time Warp), `onCritKill` (Chain, Ricochet), `blast()` Explosion,
  `slowMo(dur,f)` Zeitlupe über `timeScale()` (Gegner, Spawns, Kugeln; Spieler/Nachladen/Messung in Echtzeit).
  Barrier = `shield` pro Welle, Deflect nutzt `duckPressT` und `f.shooter`.
- Variabel statt Konstanten: `maxAmmo`, `maxLives` (`recalcRun()`), `reloadTime()`; Gegner-HP + `D.hpBonus()` ab Welle 6.
- Meta: `localStorage.reflexArenaMeta = {chips, earned, up:{heart,mag,reroll,luck,start}, unlocked:[ids]}`.
  Start-Pool `START_UNLOCKED` (alle gewöhnlichen + barrier, recycler, pierce), Freischalten 40/90/200 Chips,
  Werkstatt-Stufen `SHOP`. Chips: Kill 1, Krit-Kill 2, Welle 3+wave, ×Bounty; Gutschrift bei Game Over oder Beenden (`awardChips`).
- Gemessen (Bot, 3 Herzen, nimmt immer Karte 1): Welle 2–3, 40–66 Chips pro Run. Alles freischalten/kaufen ≈ 2.500 Chips.

### Ansager & Feedback 2.0 (v0.20)
- `EV` (vor `announcer`): Key → `[Priorität, Kategorie, Text|[Varianten]]`, Kategorien `warn 6 > flow 5 > multi 4 > react 3 > combo 2 > crit 1`
  (`lastone` = flow mit Prio 3). Zahlen `n1…n50` für „Wave X“. `announcer.say(keys, {level, force})`: `keys` auch als Folge
  (`['wave','n7','engage']`). Regeln: mind. 1,5 s Abstand, sonst verfällt; unterbrechen bei höherer Prio oder gleicher Kategorie
  mit höherem `level`; `force` für Countdown/Spielende. `music.voiceDuck(b)` senkt die Musik um 40 %.
- Modi `announcer.mode` = `all|essential|off`, `rtOnly` (Reaktionstest nur `react`/`flow`, über `window.__annMode`).
  `localStorage.reflexArenaAnn` = `{mode, vol, rt}`.
- Eigene Aufnahmen: `audio/ann/<key>.mp3`, Varianten `<key>_2.mp3`; `tools/ann_manifest.py` schreibt `audio/ann/manifest.js`
  (`window.ANN_FILES`, per `<script>` geladen → klappt auch unter `file://`). Liste aller Keys: `audio/ann/README.md`
  (bei neuen `EV`-Keys Tabelle ergänzen, sonst meldet das Skript „unbekannt“). Folgen nutzen Dateien nur, wenn alle Teile existieren.
- Combo: `comboUp()`/`breakCombo()` statt `combo++`/`combo=0`; `COMBO_MS` 10/20/30/50/75/100 (+25 × Combo), „Combo lost“ ab 20.
  Krit: `CRIT_MILESTONES` 3/5/8 HEADHUNTER/SNIPER/DEAD EYE (`CRIT_ANN`). Multikill `MULTI_WINDOW` 0,9 s, `MULTI_NAMES` … QUAD KILL, RAMPAGE.
- Reaktion: LIGHTNING < 300 ms (+150, `stats.lightning`), FAST < 400 ms, REFLEX MASTER (`fastStreak` 3 × < 400 ms, +300, `stats.reflex`),
  `justInTime(e,pos)` bei `e.charge ≥ 0,85` (+200, `stats.jit`). Verlauf: `jit, lt, rm, mm, mc`.
- Ablauf: `startCountdown(after, delay)` / `updCountdown` (`waveState='countdown'`, 4 × 0,75 s) bei Run-Start (`runStartWave`) und
  Sektorstart (`n % 5 === 1`), auch Reaktionstest; `startWave(n, afterCd)`. „Last one“ (`lastOneSaid`), wenn `toSpawn===0` und `hostiles()===1`.
- Neue Gegner: `encounter(id)` in den Spawn-Funktionen; Ansage einmal pro Run (`runSeen`, nur `INTRO_VOICE`), Info-Karte `#infoCard`
  beim allerersten Sichten (Enzyklopädie-Eintrag ohne `s`/`k`). Textzeile `showLine(text, 'warn'|'good'|'lost'|'info')` → `#annLine`.
- Stimme (v0.20.1): Aufnahmen generiert mit Kokoro TTS (`tools/ann_voice.py`, venv `.venv-voice/`, nicht committet; braucht
  Python 3.10–3.12, ffmpeg, espeak-ng). Aktiv: `af_bella`, Speed 1.0, Preset `arena` für alle Rollen. Details/Neu-Erzeugen in
  `audio/ann/README.md`. Kokoro-82M: hexgrad, Apache 2.0. Neue `EV`-Keys → Skript erneut ausführen (erzeugt nur Fehlendes).
  Keys auf `_<Zahl>` (z. B. `countdown_3`) sind eigene Keys; Varianten sind `_2`, `_3` … eines anderen Keys.
- Test-Hook: `__ra.annSay`, `annMode`, `comboUp`, `breakCombo`; `stats.killTimes` (für Messungen). Tests müssen den Start-Countdown abwarten.

### Neue Gegner & halbe Herzen (v0.19)
- `lives` ist eine Kommazahl (Schritte ½), `playerHit(force, dmg=1)`; Projektile tragen `dmg` vom Schützen (`e.dmg`:
  Roboter 1, Späher ½, Drohne ½, Boss ½). Herzanzeige `hf/hh/he` bis `maxLives`.
- Schild-Roboter: `spawnRobot({shield:true})`, `e.shielded`, Schild `e.shieldM` (Trefferzone `shield`), senkt sich nur in
  `state==='charge'` (`e.shieldUp`). `D.shieldChance()` ab W6. Enzyklopädie-ID `shieldbot`.
- Kamikaze-Drohne: `spawnKamikaze`/`updKamikaze` (Typ `kamikaze`, nicht in `hostiles()`), Ziel-x `e.tx` folgt `camX`
  nach 0,3 s mit 2,4 m/s, `e.charge` = Annäherung (Warnrand), Piepen `sfx.beep`. Detonation bei < 0,6 m: Treffer,
  wenn |x − camX| < 1 und nicht geduckt. Abschuss → `blast(pos, 2.6, 2)`. Timer `kamiT`, `D.kamiSpeed/kamiInterval/maxKami`.
- Test-Hook `__ra.quiet()` leert die Szene und pausiert Spawns, ohne die Welle zu beenden (für gezielte Tests).

### Boss Hive (v0.21)
- `BOSSES[10]='hive'`, Konstanten `HIVE` (engineHp 10, coreHp 30, `phases` mit kamiT/maxKami/drone, Phase 3 zusätzlich open/closed/shots).
  `buildHive()` (Geometrien einmalig in `hiveGeo()`/`HG`), Maßstab 1,5, Position `SZ−18`, Höhe ~6. `spawnBoss('hive')` verzweigt,
  `updBoss` → `updHive`.
- Trefferzonen `hiveZones(e)`: Einlass = `crit`, Pod = `body` (nur lebende Triebwerke), Rumpf/Flügel/Kuppel/zerstörte Pods = `hull`
  (kein Schaden, `combo−1`, im Boss-Zweig von `hitEnemy`), Klappe = `shield`, Kern = `crit`. Schaden über `hiveDamage(e,point,dmg,crit)`:
  trifft das nächstgelegene lebende Triebwerk (auch Bonus-Treffer/Explosionen), danach den Kern. `e.hp` = Summe aller Teile.
- Phasen über `hiveEnginesLeft`: ≤ 2 → Phase 2, 0 → Phase 3 (Zyklus `e.cyc` closed/open, `e.openK` schiebt die Klappe auf, Salve wie Bulwark).
  `hiveLaunch` → `spawnKamikaze(from)` (optionale Startposition). `bossFinish` sprengt bei Hive verbliebene Kamikaze/Drohnen.
- v0.21.1: Triebwerk = Ring `intake` (`body`) + kleiner Kern `dot` (`crit`, r 0,19). Phase 1 Sinus ±4,4 m, Phase 2 Ausfallschritte
  (`e.tx`, 4,2 m/s). Langsame Kugel `fireBullet(from,e,{time:HIVE.slowShot,size})` aus freiem Triebwerk (`ph.slow`, 0,6 s weißes
  Blinken über `intakeMat`, nie `.material` einfärben – kann `M.flash`/`M.dark` sein). Schilde Phase 2: `hiveShields(e,on)`,
  `x.shielded`/`x.shield` (Trefferzone `shield`), freies Triebwerk wechselt nach 2 Treffern (`e.freeHits`) oder 1 Krit.
  Gemessen (Bot): 27–32 s, 3–5 Treffer kassiert.
- Lebensbalken-Marken pro Boss in `showBossBar`. Ansagen `enginedown` (2 Varianten), `coreexposed`.
- Gemessen (Bot, perfektes Zielen, Ausweichen in eine Richtung): 23–31 s, 1–4 Treffer kassiert (Bulwark: 23–30 s).
- Test-Hook `__ra.boss()` liefert zusätzlich `kind`, `engines`, `open` und `aims` (Bildschirmpunkte der Ziele).

### Bosse (v0.18)
- `BOSSES` (Welle → Art, bisher `{5:'bulwark'}`), `bossFor(w)`; in `startWave` bei Boss-Welle `toSpawn=0` + `spawnBoss`.
  Normales Kanonenfutter pausiert (`!boss`), der Boss schickt eigene Verstärkung. `hostiles()` zählt Bosse mit.
- Boss = Gegner `type:'boss'` mit `bstate` `intro → fight → dying` (`updBoss`), Phasen über HP (`bossDamaged`),
  Lebensbalken `#bossBar` (`showBossBar/updBossBar/hideBossBar`), Abschluss `bossFinish` (Punkte, Chips, `killed`).
- Trefferzonen: `part` `crit` (Kern), `shield` (blockt, nur ohne Bonus-Treffer), `body`. Deflect macht nur 3× Schaden.
- Zielerfassung: Bosse setzen `e.trackSp`/`e.noticeSp` (überschreibt `D.track/notice`). Salven halten `e.charge`
  bei 0,99, damit der Laser nachführt; Schüsse über `canFire()`/`FIRE_GAP`.
- **Bulwark** `BULWARK` (hp 50, Phasen mit plates/spin/cool/shots/flip), Modell `buildBulwark()` (Maßstab 2,6, z = SZ−16),
  Platten `setPlates(e,n)` (setzt auch Trefferzonen neu). Musik `music.setBoss(b)` (+8 BPM, Zusatz-Ebene).
- Neuen Boss ergänzen: Eintrag in `BOSSES`, eigenes Modell/Update (oder `kind`-Weiche in `updBoss`), `BESTIARY`-Eintrag
  statt `future`, `buildPreview`-Fall, Option in `#devSpawn`, Ansager-Texte.

### Treffer-Feedback & Ansager (v0.17)
- `hitStop` (Welt friert ein; `worldScale()` = 0 statt `timeScale()`), `stopFor(s)`; gilt für Gegner, Spawns, Kugeln,
  Partikel/Trümmer/Ringe/Rauch – nicht für Fadenkreuz, Eingaben, `gameTime` (Reaktionsmessung).
- `killFx(e,pos,crit)`: Einfrieren, `debris(e)` (Teile aus `e.debris` per `scene.attach` lösen, fx-Typ `d`),
  `shockwave` (fx `r`), `smoke` (fx `s`), `fovPunch`, `sfx.killConfirm`, Hitmarker `kill` + `ringMark`.
- Treffer: `flashEnemy` (Material kurz `M.flash`, `unflash` vor Material-Wechseln!), `e.kick` Rückstoß-Neigung,
  `dmgNum` (Option `opts.dmgNums`), `sfx.impact`.
- Partikel-Pool `getPart/freePart`, max. 700 aktiv.
- Combo-Anzeige `#cbox` (`#cbig` Krit-Serie mit Stufen `t0–t4`, `#csmall` Combo), `updCritHUD`, `shatterCombo`,
  `#hud.hot` ab Serie 8, `music.setHype(s≥5)`. Alte `#critN`/`#combo` ausgeblendet.
- Einblendungen `callout` + `speedlines()`; Mehrfach-Kills `MULTI_NAMES` bis PENTA KILL, `MULTI_WINDOW` 0,8 s.
- Ausweichen: `sfx.whoosh` (`sweep`), `slowMo(0.06)`, `dodgeFx`. Getroffen: `#crack`, `heartBreak`, `music.duck`.
- Optionen `opts.shake` (Wackeln + FOV-Punch), `opts.calm` (keine Flashes/Speedlines/Glühen), `opts.dmgNums`.
- `announcer.say(key, prio)`: `PH` (Texte), `FILES` (Audiodateien, Vorrang), Browser-Sprachausgabe mit tiefer
  englischer Stimme; Wichtigeres unterbricht, sonst min. 0,7 s Abstand. Einstellungen in `reflexArenaAnn`.
  Echte Aufnahmen später: Dateien ablegen und in `announcer.FILES` eintragen.

### Enzyklopädie (v0.16)
- Seit v0.26 Teil des **Handbuchs** (Menü-Knopf „Handbuch“).
- `BESTIARY` (id, cat `enemy|boss|special`, name, model, hp, weak, from, pts, info, tip; `future:true` = geplant, `seen:true`
  = schon beim Sichten frei). Zähler `meta.bestiary[id] = {k, s}` über `killed(id)` / `seen(id)`; gespeichert bei
  Spielende und Rückkehr ins Menü. Roboter-IDs: `popup` (passiv), `armored` (`e.wasArmored`), `peeker` (`e.top<0`),
  sonst `robot`; Drohnen `armoredDrone` wenn hp > 1 beim Spawn.
- 3D-Vorschau: eigener `WebGLRenderer` (`pvR`, 240×170), `buildPreview(model)` baut Modelle aus `G`/`M`, Ergebnis als
  Data-URL in `pvCache`. **Neue Gegner/Bosse:** Eintrag in `BESTIARY` (statt `future`), `buildPreview`-Fall und
  `killed('id')` im Kill-Zweig ergänzen.
- Kiste (`pickChest`) gibt zusätzlich `20 + 2·wave` Chips (`#chestLoot`).

### Menü, Einstellungen & Tastenbelegung (v0.15)
- Hauptmenü: Modi, `#sectorRow`, Navigation (`#openShop`, `#openStats`, `#openSettings`). Pause: `#pauseKeys`,
  Upgrades, `#openSettingsP`. Einstellungen `#settings` mit Reitern `.stab`/`.spane` (keys, mouse, gfx, audio, help);
  `openSettings(from)`/`closeSettings()` kehren zu Menü oder Pause zurück; Esc schließt.
- Tastenbelegung: `ACTIONS` (id, label, Gruppe `play|pick|global`, 2 Standardbelegungen), `binds` in
  `localStorage.reflexArenaKeys`. Codes = `KeyboardEvent.code` bzw. `Mouse1–4`, `WheelUp/WheelDown`.
  Eingaben laufen über `press(code)`/`release(code)` (Tastatur, Maus ≠ links, Mausrad). Konflikte nur innerhalb
  einer Gruppe oder mit `global` → Tausch (`assignKey`). `BLOCKED` (Esc, Tab, Meta, F5/F11/F12) nicht belegbar.
  Beschriftung `keyLabel(code)` (über `navigator.keyboard.getLayoutMap`, sonst Fallback).
  `refreshKeyTexts()` aktualisiert Pause-Hilfe, Anleitung, Musik-Anzeige; Nachlade- und Kartenhinweise lesen `binds`.
- Neue Aktionen (z. B. Waffenwechsel, Spezialangriff) als Eintrag in `ACTIONS` + Fall in `press()` ergänzen.
- Effekt-Lautstärke `sfxVol` (`reflexArenaSfx`) auf `sfxBus`; Optionen `opts.fps` speichert die FPS-Anzeige.
- Achtung Tests: bei offenen Einstellungen ist das HUD ausgeblendet (`body.stats-open`) → `inner_text` leer.

### Sektoren & Herzen (v0.14)
- **Zählung (v0.23.1):** intern `wave` = **Level** 1–50; angezeigt wird „Sektor s · Welle k“ mit `waveIn(n)` (1–5) und „Lvl n“.
  Ansage „Wave k“ nutzt `n1…n5`. Texte für Spieler: Level statt globaler Wellennummer.
- `SECTORS` (10, je `name, edge, side, l1, l2, bg, floor`), `sectorOf(wave)` (0-basiert), `WAVES_PER_SECTOR` 5,
  `MAX_WAVE` 50. Station idx = Welle − 1 → Thema `SECTORS[sectorOf(idx+1)]`; `applyTheme()` setzt Lichter,
  Himmel/Nebel, Boden (bei Fahrtbeginn und `useStation`).
- Schwierigkeit `D` auf 50 Wellen: meist `a + b·exp(−(w−1)/k)` bzw. flache Lineare mit Deckel (siehe Tabelle unten).
- Speicherpunkte: `meta.sectorMax` (höchster wählbarer Start-Sektor, steigt beim Abschluss von Welle 5·s),
  Menü `#sectorSel` (`renderSectorSel`). Start ab Sektor s: `startPicks` = min(4, s−1) Startpaket-Karten
  (`openPick('start')`, `pickKind`), danach `startWave(startWaveN)`; `runChipMul` 0,75. `pickSeq` verhindert,
  dass das Ausblenden einer Kartenwahl die nächste schließt.
- Herzen: `spawnHeart` (Typ `heart`, pinke Drohne, `heartT` 20–30 s / (1 + 0,5·Medkit)), +1 Herz bei Sektor-Abschluss
  in `waveCleared`, Karte `medkit` (heilt Stufe Herzen beim Wählen), Werkstatt `second` → `secondChance` in `playerHit`.
  Gold: 300 Punkte + 5 Chips, kein Herz mehr.

### Testmodus (v0.13, `?dev`)
- `DEV` aus URL, `META_KEY` = `reflexArenaMetaDev` im Testmodus; `canPay/pay` (kostenlos), alle Karten frei.
- `saveHistory` und Rekorde (`best.*`) werden im Testmodus nicht geschrieben, Auswertung „nicht gewertet“.
- Menü `#devPanel` (Startwelle → `buildStation(n-1)` + `startWave(n)`, Unverwundbar `devGod` in `playerHit`),
  Pause `#devPause` (Karte geben, Gegner spawnen über `spawnRobot({armored|passive})`/`spawnRunner`/…,
  Welle überspringen `devSkip`), Taste K, Badge `#devBadge`.
- Für neue Gegner/Bosse: Eintrag in `#devSpawn` ergänzen, damit sie gezielt testbar sind.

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
- **Steuerung (v0.12):** Maus zielen, Linksklick schießen, **A/D** = eine Position nach links/rechts
  (5 Positionen), **S** halten (oder Leertaste) = Deckung, **R** = Nachladen (auch ungedeckt, `reloadTime()`
  0,85 s, währenddessen kein Schuss; bei leerem Magazin automatisch), Esc/P Pause, M alles stumm, N Musik,
  F FPS. W und Rechtsklick sind frei (Notiz: Spezialangriff/Waffenwechsel).
- **Leben:** 5. Treffer machen 0,8 s unverwundbar.
- **Roboter:** tauchen hinter 9 Kisten auf, warten kurz, laden einen roten Schuss auf
  (Auge blinkt, Kugel wächst), feuern max. 2× und verschwinden dann.
  Kopftreffer = doppelter Schaden. Ab Welle 4 gepanzerte Roboter (2 HP).
- **Drohnen:** fliegen zu zufälligen Wegpunkten, laden auf (Licht blinkt rot), feuern max. 3×.
  Ab Welle 6 teils 2 HP.
- **Kritische Treffer** (v0.9): Trefferzonen `part:'crit'|'body'` (`tag(e,meshes,crits)`, `e.crit` = Schwachstelle).
  Roboter-Schwachstelle `e.weak`: `'eye'` (50 %), `'core'` (Brust, 25 %), `'cell'` (Schulter-Kugel, 25 %);
  Reaktionstest, Pop-ups und Späher immer `'eye'`. Nicht-kritisches Auge bernstein (`e.eyeBase`).
  Auge hat unsichtbare Trefferzone `G.eyeHit` (0,56×0,32), weil das sichtbare Auge auf Distanz nur ~25×8 px hat.
  Krit = doppelter Schaden, Roboter +50 Pkt. `critHit()` zählt Serie (`critStreak`), Ping mit +2 Halbtönen
  pro Stufe (`sfx.crit`), Meilensteine `CRIT_MILESTONES` 3/5/8 = SHARP/LETHAL/FLAWLESS (`callout`, `sfx.sting`).
  Serienbonus `critBonus()` = +10 % pro Stufe ab dem 2. Krit, max. +50 %. Körpertreffer, Fehlschuss oder
  grüne Drohne beenden die Serie; Gold ist neutral.
- **Mehrfach-Kills** (`onKill`): Kills innerhalb `MULTI_WINDOW`=0,6 s → DOUBLE/TRIPLE/QUADRUPLE,
  Bonus `(n-1)*100*mult()`, `sfx.multi`. Einblendungen verschiedener Art kombiniert, gleiche Art ersetzt sich.
- **Munitionsanzeige** (v0.9): `updAmmoUI()` (aus `hudAll`), `LOW_AMMO`=3. Ring = SVG `#ammoRing` in `#cross`,
  wird für `MAX_AMMO` Segmente gebaut (variabel für Upgrades). Waffen-Display = Canvas-Textur `drawGunDisplay`
  (nur bei Änderung neu), Leuchtstreifen `gunStripMat`. `sfx.lowAmmo` bei den letzten 3 Schüssen.
- **Positionen** (`lane` 0–4, `LANES` = −3,2/−1,6/0/1,6/3,2, `MID_LANE`=2, `stepLane(±1)`): Kamera gleitet mit
  Schritt als Kurve (`STEP_DUR` 0,15 s, ease in-out) mit Abtauchen −0,12 m, Neigung (`rotateZ`) und
  nachziehender Waffe (`stepS` = sin über den Schritt), **kein** automatisches Ducken. Barriere 11 breit.
- **Zielerfassung (v0.12):** Beim Laden `startAim(e)` → `e.aim` (Zielpunkt) + Laser (`e.laser`, Opazität ~ Ladung,
  endet 2,2 m vor der Kamera). `updAim`: nach Positionswechsel erst `D.notice()` Reaktionszeit (0,4 → 0,15 s),
  dann Nachschwenken mit `D.track()` (1,8 + 0,25·Welle, max. 5 m/s); bei fertiger Ladung eingefroren.
  Laser = dünner Zylinder (`G.laser`, additiv) + Zielpunkt `e.ldot` am Laserende. Kugel fliegt auf den Laserpunkt (±0,15 m).
  Messung (Bot, Welle 4): Schritt bei 50 % Ladung → 18 % Treffer (v0.11: 52 %), 75 % → 6 %, 30 % → 39 %. Ausweichen, wenn geduckt **oder** |camX − aimX| > 0,9.
  `FIRE_GAP` 0,45 s Mindestabstand zwischen Gegnerschüssen (`canFire`, `lastEnemyFireT`, bei Start zurücksetzen).
- **Stationen** (`buildStation(idx)`, `STATION_LEN` 40 auf −z, `SZ` = Ursprung der aktuellen Station): Station 0 =
  klassische Kisten (`CLASSIC`), sonst `randomLayout()` (8–10 Kisten), Säulen am Rand (Deckung), Seitengebäude,
  breite Barriere (9) für drei Positionen, Farbschema aus `THEMES` (5). Wellenablauf:
  `active → break (1,2 s) → travel (TRAVEL_T 2,6 s, Überflug mit Bogen) → arrive (0,35 s) → nächste Welle`.
  Beim Fahrtbeginn verschwinden Reste der Welle, die alte Station wird nach Ankunft entfernt und
  `disposeGroup` gibt Geometrien/Materialien frei. Boden, Raster (2er-Schritte), Skyline und Lichter folgen `camZ`.
  Alle Spawn-Positionen sind relativ zu `SZ`. Reaktionstest bleibt auf Station 0, Positionswechsel gesperrt.
- **Kanonenfutter** (schießt nicht, eigener Timer `fodderT`, zählt nicht zu `hostiles()`):
  - **Läufer** (`type:'runner'`): rennt von x=±10,5 quer, 80 Pkt, Visier = Kopf 120 Pkt
  - **Pop-up** (`robot` mit `passive:true`): hell (`M.popup`), cyan Auge, steht `D.popupWindow()`,
    Reaktionszeit wird gemessen, verschwindet folgenlos (`e.quiet`)
- **Bewegte Roboter** (`e.strafe`, ab Welle 2): Sinus-Gleiten ±0,6–1,0 um `baseX`
- **Späher** (`e.top=-0.55`, ab Welle 3): nur Kopf sichtbar, Projektil kommt vom Kopf
- **Panzerung/HP sichtbar** (v0.12.1): gepanzerte Roboter `armorParts` (goldene Kanten `G.bodyEdges/headEdges`,
  Schulterplatten), gepanzerte Drohnen goldener Ring; `addPips/updPips` = HP-Balken über Gegnern mit hp > 1.
- **Entkommen** (`escaped()`): Roboter nach 2 Schüssen bzw. abfliegende Drohne → Combo weg, „ENTKOMMEN“
- „Vor dem Schuss erledigt“ bezieht sich auf schießende Gegner (`stats.tkills`)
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
  „vor dem Schuss erledigt“, Krit-Quote, längste Krit-Serie, Multi-Kills, Max. Combo, Ausgewichen, grüne Treffer.

### Schwierigkeit (Objekt `D`, abhängig von `wave`, gestreckt auf 50 Wellen seit v0.14)
| Parameter | Formel |
|---|---|
| Aufladezeit | `(0.45 + 1.15·exp(−(w−1)/12)) · (1 + 0.15·EarlyWarning)` s (Drohnen ×1,15) |
| Wartezeit vor dem Aufladen | `rand(0.35,0.8) · (0.35 + 0.65·exp(−(w−1)/10))` s |
| Gegner pro Welle (schießend) | `min(40, 8 + round(1.2·w))` |
| Max. gleichzeitig (schießend) | `min(7, 1 + ceil(0.3·(w−1)))` |
| Max. gleichzeitig aufladend | `min(4, 1 + floor((w+6)/10))` |
| Spawn-Intervall | `0.3 + 0.9·exp(−(w−1)/12)` s |
| Extra-HP | ab W16 `floor((w−6)/10)` |
| Panzer-Anteil / Drohnen-Anteil | ab W6 `min(0.45, 0.02·(w−5))` / `min(0.45, 0.15 + 0.012·w)` |
| Zielerfassung | Nachschwenken `min(5, 1.8 + 0.065·w)` m/s, Reaktionszeit `max(0.15, 0.4 − 0.005·w)` s |
| Kanonenfutter | Intervall `rand(0.9,1.6)·max(0.45, 1 − 0.015·(w−1))`, max. `min(7, 3 + floor(w/8))` |
| Projektil-Flugzeit | `max(0.22, 0.3 − 0.002·(w−1))` s |
| Musik | `min(150, 110 + 0.82·(w−1))` BPM |

## Bekannte Punkte / offen
- Schwierigkeit und Empfindlichkeit mit echter Maus abstimmen (Welle 1 entschärft:
  ohne Gegenwehr jetzt 1 statt 2 Leben in 6 s verloren).
- Bewertungsstufen (`ratingFor`) gelten für beide Modi; für den Reaktionstest evtl. eigene Stufen.
- Waffenmodell ist sehr simpel (Boxen), Gegner ebenfalls Low-Poly.
- Robotermodell skaliert per `RS=1.25`, Versteck-Tiefe `HID=2.8`.

## Roadmap (mit Feedback von Raphael, 12.12.2026)
- **v0.9 Treffer-Feedback & Übersicht** — erledigt (v0.9.0)
  - **Munitionsanzeige** (Feedback Raphael: „Munition unübersichtlich“), gleiche Farblogik überall:
    1. Munitionsring ums Fadenkreuz (Hauptanzeige, Blick bleibt am Ziel): ein Segment pro Schuss,
       letzte 3 rot, letzter pulsiert; bei 0 „NACHLADEN ▼“ direkt am Fadenkreuz statt unten rechts.
    2. Digitaldisplay hinten auf der Waffe zählt runter (cyan → ab 3 rot, bei 0 blinkend „00“),
       Leuchtstreifen der Waffe (`g3`) wird mit rot.
    3. Ton: ab den letzten 3 Schüssen leicht höherer, metallischer Unterton beim Schuss.
    4. Leiste unten rechts bleibt, zusätzlich Zahl „5 / 8“. Nicht oben rechts (Blick ist am Fadenkreuz).
    Alles für variable Magazingröße bauen (Upgrades in v0.10 können `MAX_AMMO` ändern).
  - **Kritische Treffer & Krit-Serien** (Wunsch Fabian, wie in schnellen Shootern):
    1. Schwachstellen rot leuchtend und pro Roboter variabel: Auge (Standard), Brustkern oder
       Energiezelle an der Schulter. Drohne: Licht, Läufer: Visier. Gepanzerte: nur Schwachstelle macht vollen Schaden.
    2. Sound: heller, metallischer „Ping“ (Sinus ~2,6 kHz + Obertöne + Klick), klar anders als der normale
       Treffer. In der Serie steigt die Tonhöhe pro Krit um 2 Halbtöne (max. 6 Stufen) → Serie hörbar.
       Meilensteine 3/5/8 mit kurzem Akkord-Sting.
    3. Anzeige: Krit-Hitmarker rot/gold, größer, kurzer Pop; schwebender Text „KRIT“ gold;
       Serienzähler klein unter dem Fadenkreuz („KRIT ×4“); bei 3/5/8 kurze Einblendung
       („SCHARFSCHÜTZE“, „PRÄZISION“, „UNAUFHALTSAM“), oben mittig, blockiert nicht die Sicht.
    4. Serie = aufeinanderfolgende Treffer in Schwachstellen; Körpertreffer oder Fehlschuss beendet sie.
       Bonus +10 % Punkte pro Serienstufe (max. +50 %), getrennt von der normalen Combo.
    5. Statistik: Krit-Quote und längste Krit-Serie in Auswertung und Verlauf. Im Reaktionstest gibt es
       Sound/Anzeige, aber keinen Punkte-Einfluss.
- **v0.10 Stationen & Ausweichen** — erledigt (v0.10.0).
  Ursprüngliche Notiz: Kamerafahrt zwischen Wellen zu neuen, zufälligen Abschnitten; Deckungswechsel mit A/D.
  Kein freies WASD-Movement (würde Lightgun-Zielprinzip und Messbarkeit aufgeben).
  Steuerung (Vorgabe Fabian, 12.12.2026, präzisiert):
  - **S** = in Deckung gehen (halten).
  - **A / W / D** = aus der Deckung links / mittig / rechts auftauchen (wählt die Position, an der man
    wieder hochkommt → Ausweichen durch Positionswechsel).
  - **R** = Nachladen, **nur noch mit R** (kein automatisches Nachladen in der Deckung mehr).
  - Noch zu klären: Rechtsklick/Leertaste als Alternative für Deckung behalten? R überall oder nur in Deckung?
- **v0.11 Upgrades + Meta-Fortschritt** — erledigt (v0.11.0). Konzept (abgenommen 12.12.2026):
  - **Designregel:** Upgrades belohnen Treffsicherheit und Tempo, ersetzen das Zielen nicht
    (kein Auto-Aim, keine Riesen-AoE). Reaktionstest bleibt ohne Buffs.
  - **Auswahl nach jeder Welle, 1 aus 3 Karten** (Pack-Opening-Gefühl):
    1. Welle geschafft → Zeitlupe/Freeze, Musik gedämpft + Riser.
    2. 3 Karten fliegen verdeckt rein, Rückseite leuchtet in Seltenheitsfarbe (Vorahnung).
    3. Aufdecken per Klick oder automatisch nacheinander mit Flip-Sound. Episch: lila Blitz, tieferer Sound.
       Legendär: Verzögerung, Karte zittert, goldene Lichtstrahlen, Bildschirm-Flash, eigener Sting.
    4. Wahl per Klick oder Taste 1/2/3; gewählte Karte fliegt in Upgrade-Leiste unten links, Rest zerfällt.
    5. 1× „Neu ziehen“ pro Run (mehr über Meta-Fortschritt).
    6. Alle 5 Wellen **Kiste** statt Karten: springt auf, mind. eine Karte episch oder besser.
    Während der Wahl läuft keine Spielzeit.
  - **Seltenheiten:** Gewöhnlich (Cyan) 60 %, Selten (Blau) 28 %, Episch (Lila) 10 %, Legendär (Gold) 2 %;
    Chancen steigen leicht mit der Welle. Gleiche Karte erneut → Stufe I → II → III.
  - **Karten** (englische Namen, Effekt deutsch):
    | Karte | Seltenheit | Effekt |
    |---|---|---|
    | Armor Piercer | gewöhnlich | Körpertreffer knacken Panzer sofort |
    | Piercing Rounds | selten | Schuss durchschlägt erstes Ziel, trifft das dahinter |
    | Scatter Shot | selten | 3 Schrotkugeln im kleinen Kegel, nur die mittlere kann kritten; kostet 2 Schuss |
    | Ricochet | episch | Krit-Kill: Kugel springt auf nächsten Gegner |
    | Overcharge | episch | Jeder 5. Schuss doppelter Schaden + kleine Explosion |
    | Chain Lightning | legendär | Krit-Kill: Blitz springt auf 2 Gegner in der Nähe |
    | Extended Mag | gewöhnlich | +3 Schuss pro Stufe |
    | Speed Loader | gewöhnlich | 40 % schneller nachladen |
    | Recycler | selten | Jeder Krit gibt 1 Schuss zurück |
    | Last Word | episch | Letzte Kugel im Magazin: dreifacher Schaden + Explosion |
    | Extra Heart | gewöhnlich | +1 Herz (maximal und sofort) |
    | Early Warning | gewöhnlich | Gegner laden 15 % langsamer auf |
    | Barrier | selten | Schild blockt 1 Treffer pro Welle |
    | Vampire | episch | Alle 12 Krits +1 Herz |
    | Deflect | legendär | Abtauchen in den letzten 150 ms vor dem Einschlag wirft die Kugel zurück, tötet den Schützen |
    | Quickdraw | gewöhnlich | Kills unter 400 ms doppelte Punkte |
    | Steady Hands | selten | Ein Fehlschuss alle 10 s bricht die Combo nicht |
    | Focus | episch | Kill unter 300 ms → 1,5 s Zeitlupe |
    | Time Warp | legendär | Krit-Serie 5 → 3 s Zeitlupe für alles außer dem Spieler |
    | Gold Rush | gewöhnlich | Goldene Kristalle doppelt so oft |
    | Bounty | selten | +50 % Meta-Währung in diesem Run |
    | Glass Cannon (verflucht) | episch | Doppelte Punkte und Schaden, −2 Herzen |
    | All In (verflucht) | episch | Krits dreifache Punkte, jeder Fehlschuss −100 |
    Verfluchte Karten rot gerahmt. **Set-Bonus „Precision Build“** bei 3 Krit-Karten (z. B. Recycler,
    Ricochet, Vampire): Schwachstellen leuchten heller und sind 15 % größer.
  - **Meta-Fortschritt (Idee Raphael):** Währung **„Chips“** für Kills, mehr für Krits, Bonus pro Welle;
    bleibt nach dem Run. **„Werkstatt“** im Menü: +1 Start-Herz (2×), +1 Basis-Magazin, +1 Neu ziehen pro Run,
    Glück (bessere Seltenheiten), Start mit 1 zufälligen gewöhnlichen Karte und **Freischalten neuer Karten**
    (Pool startet nur mit gewöhnlichen + einigen seltenen). **Start bewusst schwer: 3 statt 5 Herzen**,
    Herzen über Werkstatt zurückkaufen.
  - **Balancing:** Die meisten Gegner haben 1 HP → ab Welle 6 mehr HP oder Schilde, damit Schadens-Upgrades
    zählen. Abstimmung per Auto-Aim-Bot-Vergleich.
- **v0.12 Ausweichen überarbeitet** — erledigt (v0.12.0).
- **Geplante Reihenfolge ab v0.13** (Vorschlag, Stand 12.12.2026):
  - **Zielumfang (Fabian, 12.12.2026):** fürs Erste **50 Level/Wellen**, **Final Boss in Welle 50**.
    Schwierigkeitskurve (Objekt `D`) muss dafür auf 50 Wellen gestreckt werden (heute erreichen einige Werte
    ihr Minimum schon um Welle 10).
  - **Aufteilung in kleine, testbare Versionen** (abgenommen von Fabian, 12.12.2026):
    | Version | Ziel |
    |---|---|
    | v0.13 | (erledigt, v0.13.0) **Testmodus** (`?dev`): unendlich Chips, alles freigeschaltet, Startwelle wählen, unverwundbar, Karten geben, Welle überspringen, Gegner spawnen; eigener Spielstand, nichts wird gewertet |
    | v0.14 | (erledigt, v0.14.0, inkl. Herz-Optionen 1–4) **Sektoren** (10 × 5 Wellen) mit eigener Optik, Schwierigkeit auf 50 Wellen gestreckt, HUD „Sektor 2 · Welle 7“, **Sektoren als Speicherpunkte**: Start ab jedem erreichten Sektor wählbar (Balancing offen: weniger Chips / Ausgleichskarten beim späteren Einstieg) |
    | v0.15 | (erledigt, v0.15.0) **Neuer Startbildschirm + Einstellungen**: Reiter Steuerung (frei belegbare Tasten inkl. Maustasten/Mausrad, Konflikterkennung, Standard), Maus, Grafik, Audio (neu: Effekt-Lautstärke), Anleitung; aus Menü und Pause erreichbar |
    | v0.16 | (erledigt, v0.16.0) **Gegner-Enzyklopädie** (Karten mit 3D-Vorschau, Leben, Schwachstellen, Tipps; erst nach Abschuss bzw. Sichtung sichtbar, Rest „?“; Abschuss-Zähler) + **Kiste als Sektor-Belohnung** (zusätzlich Chip-Paket, später Fragmente) |
    | v0.17 | (erledigt, v0.17.0) **Treffer-Feedback/Krit-Combo** (Feedback Raphael) + **Ansager** (Browser-Sprachausgabe) |
    | v0.18 | (erledigt, v0.18.0) **Boss-System** (Lebensbalken, Phasen, Salven-Angriff) + Boss **Bulwark** (Welle 5) |
    | v0.19 | (erledigt, v0.19.0) **Schild-Roboter + Kamikaze-Drohne** + halbe Herzen |
    | v0.20 | (erledigt, v0.20.0) **Ansager & Feedback 2.0**: Combo-/Krit-/Multikill-/Reaktions-Meilensteine, Wellenablauf, Warnungen, Prioritäten, Musik-Absenkung, Varianten, Ordner für eigene Aufnahmen |
    | v0.21 | (erledigt, v0.21.0) Boss **Hive** (Welle 10), Angriffsart Beschwörung |
    | v0.22 | (erledigt, v0.22.0) **Sound 2.0** auf Sample-Basis (Dateien sind Godot-tauglich): Klang pro Gegner-Angriffsart (Laser, Kugelfeuer, Explosion, Blitz, Flamme), bessere Treffer/Explosionen, Grundlage für Waffensounds |
    | v0.23 | (erledigt, v0.23.0) **Waffen 1:** Waffenwechsel (Mausrad/Q), Gewehr + Schrotflinte (eigene Sounds), Scatter-Shot-Karte umbauen |
    | v0.24 | (erledigt, v0.24.0) **Waffen 2 – Energiewaffen:** Energie-Umbau (Ion-Pistole, Präzisionsgewehr, Streu-Blaster), **Loadout 2 Slots**, **Impulsgewehr** (3er-Salve), **Plasma-Sturmgewehr** (vollautomatisch, Überhitzung) |
    | v0.25 | (erledigt, v0.25.0) **Waffen 3:** **Schwerer Blaster** (Krit ×3), **Railgun** (aufladen, durchschlägt alles), **Granaten** auf der rechten Maustaste: EMP (Reboot 1,5 s), Explosion, Mörser (trifft hinter Deckung), **Waffenkammer** nach jedem Sektor (Loadout neu wählen) |
    | v0.26 | (erledigt, v0.26.0) **Übersicht:** Pistolen-Nerf, Werkstatt-Tabs, Loadout-Karten, Waffenbeschreibungen, Handbuch mit Anleitung/Waffen, gleich große Karten |
    | v0.27 | (erledigt, v0.27.0) **Karten 2.0:** Waffen-Mods (Karte einer der 2 Waffen zuordnen, bleiben für den Run an der Waffe, max. 3, am Modell sichtbar) + Spieler-Karten (global), waffenspezifische Karten, mehr Set-Boni |
    | v0.28 | (erledigt, v0.28.0) **Flammenwerfer-Bot + Tesla-Bot** (Angriffsarten Flamme = Dauerstrahl, nur Positionswechsel; Blitz = springt über, Ducken) – nutzen das Robotermodell |
    | v0.29 | (erledigt, v0.29.0) **Waffen-Upgrades 2.0:** Loot in 5 Stufen, 6 Kategorien, Spezialmunition, Fundglück, dauerhaftes Inventar |
    | v0.30 | (erledigt, v0.30.0) **Werkstatt-Schmiede:** Inventar, Waffen umbauen, Fusion (2:1 + Chips), Zerlegen in Fragmente |
    | v0.31 | (erledigt, v0.31.0) **Menü & Werkstatt:** Startbildschirm Arcade/Aim Trainer, Einsatzvorbereitung mit Sektor-/Slot-Karten, Shop (kaufen) und Werkstatt (umbauen) getrennt |
    | v0.32 | (erledigt, v0.32.0) **English & Mods:** alles auf Englisch, Workshop Weapons/Mods mit Filtern, Shop › Mods, Balancing-Fix |
    | v0.33 | (erledigt, v0.33.0) **Health, Armor & Shield:** 100 HP, Shield-Ladungen, Armor-Platten, Gear-Shop, 2 Mods + 1 Versorgung, Karten/Perks entfernt |
    | v0.34 | (erledigt, v0.34.0) **Granaten 2.0:** Airburst, stärkere Wirkung, Effekte, 1 Ladung pro Welle |
    | v0.35 | **Elemente:** Eis und Feuer (Zustände an Gegnern), Element-Kombos statt Sets |
    | v0.36 | **Sektoren mit eigenem Spielgefühl** (Mechanik statt Grafik): Gegner-Schwerpunkt, Modifikator/Gefahr und Musik-Variante pro Sektor, günstige Optik (Licht, Nebel, Partikel) |
    | → | **Godot-Entscheidung** (spätestens hier; vorher optional ein kleiner Godot-Prototyp zum Vergleich) |
    | danach | Je nach Entscheidung in Godot oder weiter im Web: Bosse Twin Sentinels, Juggernaut, Phantom, Mk II, **Overmind** (W50); Gegner Roboterhund, Frösche, Granaten-Bot, Self-Repair-Bot, Scharfschütze, Mörser, Tarn; echte 3D-Modelle; Sektor-Optik komplett; Karten mit sichtbarer Wirkung; Jahreszeiten/Events; Spielernamen + Rangliste (Steam); neues Menü-Design |
  - **Feedback Raphael (12.12.2026, 20:44), für später einplanen:**
    - **Treffer-Feedback muss „geiler“ werden:** z. B. kurzer Hit-Stop (wenige ms Einfrieren) bei Kills/Krits,
      größere Explosionen und Trümmer, Schadenszahlen, Bildschirm-Puls bei Krits, kräftigere Sounds.
    - **Krit-Combo fett sichtbar:** große Serienanzeige (z. B. unten mittig) mit steigender Intensität
      (Größe, Farbe, Flammen/Glühen), Meilensteine bildschirmfüllend statt nur Text oben.
    - **Karten sollen das Gameplay optisch verändern, keine reinen Passivboni:** jede Karte bekommt einen
      sichtbaren Effekt (z. B. Extended Mag → größere Trommel an der Waffe, Speed Loader → Nachlade-Animation
      mit Funken, Barrier → sichtbarer Schild vor dir). Reine Zahlenkarten überarbeiten oder ersetzen.
    - **Elemente** (Feuer, Eis, Blitz …): Element-Munition als Karten, z. B. Feuer = Brennschaden + Flammen-
      Tracer, Eis = verlangsamt/friert bei Krit ein (zerspringt), Blitz = Kettenblitz; ggf. Element-Kombos.
      Passt gut zum Waffen-Update (v0.18/v0.19) oder als eigene Version davor.
  - **Herzen wieder auffüllen** (Wunsch Fabian, Vorschlag offen): Optionen Herz-Drohne (seltenes schnelles
    Ziel, Abschuss = +1 Herz), Heilung nach jedem Boss, „Perfekte Welle“ (kein Treffer) = +1 Herz,
    Heilkarte (sofortige Wirkung, aufwertbar), Werkstatt-Upgrade „Zweite Chance“ (einmal pro Run mit 1 Herz
    überleben). Goldener Kristall gibt aktuell +1 Herz.
  - **Ansager-Stimme (Feedback Fabian, 13.12.2026):** Timing passt, die Browser-Sprachausgabe klingt aber schlecht.
    Bleibt vorerst so – **Fabian liefert eigene Sounds**. Einbau: Dateien z. B. unter `audio/ann/<key>.mp3` ablegen
    und in `announcer.FILES` eintragen (haben Vorrang vor der Sprachausgabe). Benötigte Keys/Texte:
    double „Double kill“, triple „Triple kill“, quadra „Quadra kill“, penta „Penta kill“, sharp, lethal, flawless,
    precision „Precision build“, deflected, second „Second chance“, sector „Sector cleared“, newsector „New sector“,
    gameover „Game over“, record „New record“, boss „Boss incoming“, bossdown „Boss defeated“, phase „Phase two/three“.
    Empfehlung: MP3 oder OGG, mono, 44,1 kHz, Stille am Anfang/Ende abgeschnitten, Lautstärke normalisiert.
    Achtung: Dateien werden über `fetch`/`Audio` geladen → funktioniert online; lokal per `file://` je nach Browser eingeschränkt.
  - **Intelligentere Gegner statt Masse (Fabian, 14.12.2026, später):** ab höheren Leveln nicht nur mehr Gegner, sondern
    bewegliche: laufende, springende, sich duckende, fahrende Gegner. Mehr Trefferzonen mit Wirkung (z. B. Beine → langsamer).
    Ziel: Es soll um Aim gehen, nicht um Dauerfeuer/Massenschaden durch Builds. Vor/zusammen mit „Sektoren mit eigenem Spielgefühl“.
  - **Neue Gegner-Ideen (Fabian, 13.12.2026):**
    - **Self-Repair-Bot:** Bei Treffern fallen Teile ab (Arme/Kanone), er läuft los und sammelt sie wieder ein –
      in dieser Phase muss man ihn erledigen, sonst repariert er sich vollständig.
    - **Granaten-Bot:** wirft langsam fliegende Granaten in Bögen. Granaten lassen sich in der Luft abschießen, die
      Explosion trifft umstehende Bots. Der Explosion kann man nicht ausweichen, nur in Deckung gehen.
    - **Roboterhund** (vierbeinig, Gewehr auf dem Rücken): läuft von Kiste zu Kiste, bleibt stehen und schießt.
    - **Grashüpfer/Frösche:** springen in Bögen von links nach rechts bzw. von Kiste zu Kiste – Sprungkurven sind
      schwerer zu treffen als lineare Läufer.
    - **Flammenwerfer-Bot** (Fabian, 13.12.2026): Flammenstrahl über eine Spur, dauert an → nur Positionswechsel hilft.
    - **Tesla-Spule/Tesla-Bot** (Fabian, 13.12.2026): lädt sichtbar Blitze auf, Entladung springt zwischen Spulen/auf den Spieler.
  - **Sektoren zu ähnlich (Feedback Fabian, 13.12.2026):** Unterschiede bisher nur Farben/Licht. Vor Godot: Unterschiede über
    Spielmechanik (Gegner-Schwerpunkt, Sektor-Modifikator wie Dunkelheit/Nebel/Tesla-Felder, Musik-Variante). Komplett eigene
    Optik (Modelle, Kulissen, Shader) erst nach der Godot-Entscheidung, weil Grafik nicht übertragbar ist.
  - **Gegner-Fahrplan (Vorschlag, je Sektor ein neuer Gegner):** S2 (W6) Schild-Roboter · S3 (W11) Kamikaze-Drohne ·
    S4 (W16) Roboterhund · S5 (W21) Grashüpfer/Frösche · S6 (W26) Granaten-Bot · S7 (W31) Self-Repair-Bot ·
    S8 (W36) Scharfschütze · S9 (W41) Mörser-Roboter / Tarn-Roboter · S10 Elite-Varianten. Splitter und
    Reparatur-Drohne als spätere Ergänzung. Reihenfolge kann sich mit den Bossen noch verschieben.
  - **Unterschiedlich starke Angriffe (Fabian, 13.12.2026):** Schwer zu treffende Gegner machen nur ein halbes Herz
    Schaden (umgesetzt ab v0.19: halbe Herzen).
  - **Boss- und Gegner-Konzept (v0.15 ff.):** Bosse: W5 Bulwark (rotierende Schildplatten, Kern kurz frei,
    3er-Salven), W10 Hive (Mutterschiff, Kamikaze-Drohnen, erst 4 Triebwerke, dann Kern), W15 Twin Sentinels
    (zwei Türme, abwechselnd, Schwachstelle nur beim Laden offen), W20 Juggernaut (marschiert auf dich zu,
    Platten fallen ab, Zeitdruck), W25 Phantom (teleportiert, Hologramm-Doppelgänger nicht treffen),
    W30–45 Mk-II-Varianten, W50 Overmind (3 Phasen: Schildknoten → Schwarm + Laserwalzen → offener Kern).
    Boss-Angriffsarten: Salve (Wechsel), Laserwalze (Wechsel oder Ducken), Schockwelle (nur Ducken), Mörser
    (nur Wechsel). Gegner: W6 Schild-Roboter, W11 Kamikaze-Drohne, W16 Scharfschütze, W21 Splitter,
    W26 Reparatur-Drohne, W31 Mörser-Roboter, W36 Tarn-Roboter, W41+ Elite-Varianten. Sektoren mit eigener
    Optik (Stadt, Industrie, Hafen, Rechenzentrum, Orbitalstation …). Boss-HP-Balken, eigene Musik-Ebene.
  - **Waffen-Konzept 2.0 (13.12.2026, abgenommen):** Energiewaffen statt Patronen (Gegner sind Roboter), Grundtypen angelehnt an
    Halo/Destiny, aber eigene Namen/Werte. Jede Waffe trainiert eine andere Zielfähigkeit: Ion-Pistole (Flicks), Impulsgewehr
    (3er-Salve, ruhig halten), Plasma-Sturmgewehr (vollautomatisch, Überhitzung statt Magazin, Tracking), Präzisionsgewehr
    (Distanz), Schwerer Blaster (Krit ×3), Streu-Blaster (Nahbereich), Railgun (aufladen, Timing). **Loadout: 2 Waffen pro Run**
    + 1 Granatenart (rechte Maustaste, 2 Ladungen pro Welle, +1 alle 10 Kills). MP und Raketenwerfer gestrichen (Überschneidung).
  - **Waffen-Konzept (v0.23/v0.24, alt)** (Wunsch Fabian): **Schrotflinte** (Streuschuss), **Gewehr** (weniger Schuss, mehr Durchschlag/
    Schaden), **MP/Maschinengewehr** (hohe Feuerrate, großes Magazin, wenig Schaden), **Granatwerfer** (Flächenschaden,
    wenig Munition). Alle in der Werkstatt mit Chips **freischaltbar**. Waffenwechsel per **Mausrad oder Q**;
    **rechte Maustaste** = Spezialangriff (pro Waffe eigener, z. B. Granate, Zielfernrohr, Dauerfeuer).
    W ist ebenfalls frei. Achtung: Karte „Scatter Shot“ überschneidet sich mit der Schrotflinte → umbauen
    (z. B. „+Schrotkugeln“ nur für die Schrotflinte) oder ersetzen. Designregel bleibt: Waffen belohnen Zielen,
    der Granatwerfer braucht deshalb wenig Munition/lange Ladezeit.
  - **Godot-Mehraufwand (Analyse 13.12.2026):** Bei einem Wechsel wird **der gesamte Code neu geschrieben** (JS → GDScript,
    Three.js → Godot-Szenen, DOM-Menüs → Godot-UI). Übertragbar ist alles, was kein Code ist: Spielregeln, Balancing-Formeln
    (`D`), Karten-/Gegner-/Boss-Daten, Wellenablauf, gemessene Werte, Audiodateien (Ansager, Samples), Tests als Spezifikation.
    Daraus die Regel: **Vor dem Wechsel Mechanik und Balancing bauen** (das Portieren ist dann Übersetzung mit fertiger Vorlage),
    **danach Präsentation** (Modelle, Sektor-Optik, Karteneffekte, Menü-Design, Jahreszeiten) und **Plattform** (Rangliste/Namen →
    Steam-Ranglisten). Sounds als Dateien statt Synthese-Code. Gegner mit neuem Körperbau (Hund, Frösche) und die Bosse
    (große Modelle) nach hinten, Gegner auf Roboter-Basis (Flammenwerfer, Tesla) davor.
  - **Entscheidungspunkt nach v0.27 (nach Waffen, neuen Gegnern, Sektoren, Elementen): Steam / Plattform** (besprochen 12.12.2026). Erst wechseln, wenn die
    Spielmechanik steht. Optionen:
    1. **Schnell auf Steam:** Web-Version mit Tauri oder Electron verpacken, Steam-Funktionen über
       steamworks.js. Wenig Aufwand, gleiches Spiel.
    2. **Besser auf Steam:** Neubau in **Godot** (natives Programm: weniger Eingabeverzögerung, freie Bildrate,
       Editor, echte 3D-Modelle, saubere Projektstruktur; **GodotSteam** liefert Erfolge, Steam-Ranglisten,
       Cloud-Saves → würde v0.16 ohne eigenen Server lösen). Nachteil: kompletter Neubau, Spielen per Link
       umständlicher (Web-Export ~30–40 MB), langsamere Iteration.
    Steam: 100 US-Dollar Gebühr pro Spiel (zurück ab 1.000 US-Dollar Umsatz), 30 % Umsatzanteil.
    Wird entschieden, bevor die Rangliste gebaut wird, da Steam-Ranglisten das Backend ersetzen könnten.
  - **Sound-Konzept (Wunsch Fabian, 13.12.2026):** Schüsse und Gegnerangriffe klingen zu langweilig → „Sound 2.0“ (v0.22).
    - **Waffensounds:** jede Waffe eigener, wuchtiger Sound (Schuss aus Schichten: Knall/Transiente, Körper, Mechanik,
      Hall-Ausklang), Nachlade-Geräusche pro Waffe, leere Waffe „Klick“. Kommt mit den Waffen (v0.23/v0.24), Engine in v0.22.
    - **Gegnerschüsse je Angriffsart:** Laser (Aufladen + Zischen), Kugelfeuer (Salven-Rattern), Explosionen (Granaten,
      Kamikaze, Mörser), Blitz-Attacken (Knistern + Entladung), evtl. **Flammenwerfer** (Rauschen/Fauchen, Dauerangriff).
      Hörbar unterscheidbar, damit man Angriffe am Klang erkennt; Richtung per Stereo-Pan.
    - Neue Angriffsarten (Blitz, Flammenwerfer) brauchen passende Gegner/Bosse → beim Gegner-Fahrplan zuordnen
      (z. B. Flammenwerfer-Roboter auf kurze Distanz, Blitz bei Boss Twin Sentinels).
    - **Offen:** reine WebAudio-Synthese (heute) vs. lizenzfreie Samples (CC0, z. B. Kenney, Sonniss-GDC-Pakete) als Basis +
      Synthese-Schichten. Samples klingen deutlich besser, kosten ~1–3 MB.
  - **Loot statt Skill-Tree (abgenommen 14.12.2026):** Waffen-Upgrades als Loot in 5 Stufen, Fusion 2:1 + Chips, Zerlegen in
    Fragmente (v0.30). Werkstatt-Skill-Tree **gestrichen** (Fusion/Inventar sind der Grind); Sets → Element-Kombos (v0.31).
  - **Karten 2.0 / Skill-Tree (abgenommen 13.12.2026):** pro Run zufällige Karten (Waffen-Mods + Spieler-Karten + Sets),
    dauerhaft ein **Skill-Tree in der Werkstatt** statt der flachen Liste (= Grind). Kein Skill-Tree pro Run. Waffenpreise
    (150–250) später mit dem Skill-Tree neu abstimmen (Messung: 40–66 Chips pro Run).
  - **Grind-Konzept** (Wunsch Fabian): mehr Karten und **aufwertbare Karten** (dauerhafte
    Kartenstufen in der Werkstatt, z. B. über Karten-Fragmente aus Kisten), ggf. Waffen-Upgrades;
    alternativ/zusätzlich **weniger Chips** pro Run. Ziel: Fortschritt über viele Runs spürbar halten.
  - **Skins (Idee Fabian, 13.12.2026):** kaufbare Optiken für Waffenmodelle (später evtl. Gegner/Fadenkreuz). Präsentation →
    nach der Godot-Entscheidung (echte Modelle/Materialien); Grundlage: Waffen haben schon eigene Modell-Gruppen (`wModels`).
  - **Rangliste-Konzept** (Wunsch Fabian): Spielername (nur Spitzname, keine weiteren Daten),
    Ranglisten für Wellenmodus (Punkte/Welle) und Reaktionstest (Ø ms). Braucht ein Backend (z. B. Supabase,
    kostenlos). Hinweise: Ergebnisse kommen vom Browser → fälschbar (Plausibilitätsprüfungen), Hardware
    (Maus, Hz, Latenz) verzerrt Reaktionszeit-Vergleiche, Upgrades/Werkstatt verzerren Punkte → evtl. getrennte
    Wertung oder Saison-Resets.
- **Idee: Bereich „Aim Trainer“ (Fabian, 13.12.2026):** eigener Menü-Bereich neben den Waves mit
  - **echtem Reaktionstest** (reine Reaktionsmessung, z. B. Farbwechsel/Signal → Klick, viele Durchgänge, Ø/Median/Streuung,
    unabhängig von der Spielszene) und
  - **Aimtest** (Treffsicherheit/Zielgeschwindigkeit: z. B. Flicks auf erscheinende Ziele, Tracking bewegter Ziele,
    Ziele/min, Genauigkeit, Zeit pro Ziel).
  Der heutige 60-s-Reaktionstest wandert dorthin. Eignet sich vor der Godot-Entscheidung (Spielregeln + Messlogik übertragbar),
  Menü-Optik danach. Statistik-Bildschirm um die neuen Modi erweitern.
- **Idee: Jahreszeiten & Events** (Fabian, 12.12.2026): wechselnde Layouts/Optik je Jahreszeit (Winter,
  Frühling, Sommer, Herbst) automatisch nach Datum, plus Sonder-Events (z. B. Halloween, Weihnachten, Silvester,
  Ostern). Umsetzung als Theme-Konfiguration (Farbpalette, Nebel/Himmel, Partikel wie Schnee/Blätter/Blüten,
  Gegner-Skins, ggf. Musik-Variante, Event-Kisten/-Karten); passt zum bestehenden `THEMES`-System der Stationen.
  Option in den Einstellungen, um ein Theme manuell zu wählen.
- Messwerkzeug: Auto-Aim-Bot-Vergleich (Ziele/min, Kills, Welle) zwischen Versionen hat sich bewährt.

## Ideen für später
1. Empfindlichkeit eher als „Pixel pro cm Mausweg“ statt cm/360° (Lightgun-Cursor, keine Kameradrehung)
2. Bessere Modelle/Effekte
3. Desktop-App-Version (z. B. Tauri/Electron) oder Port nach Godot, falls es ein „echtes“ Spiel werden soll

## Testen
```
pip install playwright && playwright install chromium
python3 tests/smoke_test.py
python3 tests/update_test.py
```
Manuell: `index.html` im Browser öffnen (unter macOS: `open index.html`).
