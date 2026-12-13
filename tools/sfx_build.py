#!/usr/bin/env python3
"""Sound-Samples für Reflex Arena (Sound 2.0).

1) Import (nur wenn --src angegeben): wählt Samples aus den CC0-Rohpaketen, macht sie mono, schneidet Stille ab,
   kürzt mit Ausblendung, normalisiert auf -1 dBFS Spitze und speichert sie als audio/sfx/<name>_<n>.mp3.
2) Bank: bündelt alle audio/sfx/*.mp3 base64-kodiert in audio/sfx/bank.js (window.SFX_BANK). Das Spiel lädt die Bank
   per <script> – funktioniert online und lokal (file://, wo fetch() blockiert ist).

Rohpakete (alle CC0, OpenGameArt): https://opengameart.org/content/50-cc0-sci-fi-sfx · /100-cc0-sfx · /100-cc0-sfx-2 ·
/75-cc0-breaking-falling-hit-sfx · /25-cc0-bang-firework-sfx (rubberduck) · /63-digital-sound-effects-lasers-phasers-space-etc (Kenney).
Die ZIPs in einen Ordner entpacken (je Paket ein Unterordner mit dem ZIP-Namen) und mit --src angeben.

Aufruf:
    python3 tools/sfx_build.py                       # nur bank.js neu bauen (z. B. nach Austausch einer mp3)
    python3 tools/sfx_build.py --src ~/sfx_raw       # Auswahl neu importieren + Bank bauen
Benötigt ffmpeg.
"""
import argparse, base64, json, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'audio' / 'sfx'

# Name → Liste von (Paket-Ordner, Datei, max. Länge in s). Mehrere Einträge = Varianten (zufällig gewählt).
SOURCES = {
    # Spieler
    'gun':       [('25-CC0-bang-sfx', 'shot_01.ogg', .35), ('25-CC0-bang-sfx', 'shot_03.ogg', .3), ('sci-fi-sfx', 'shoot_01.ogg', .25)],
    'rifle':     [('25-CC0-bang-sfx', 'cannon_03.ogg', .6), ('25-CC0-bang-sfx', 'bang_02.ogg', .6)],
    'shotgun':   [('25-CC0-bang-sfx', 'bang_10.ogg', .7), ('25-CC0-bang-sfx', 'bang_06.ogg', .7)],
    'rack':      [('100-CC0-SFX_0', 'tools_03.ogg', .35)],
    'swap':      [('100-CC0-SFX_0', 'switch_02.ogg', .25)],
    'click':     [('100-CC0-SFX_0', 'switch_01.ogg', .15)],
    'magout':    [('sfx_100_v2', 'sfx100v2_switch_01.ogg', .2)],
    'magin':     [('sfx_100_v2', 'sfx100v2_metal_hit_02.ogg', .2), ('sfx_100_v2', 'sfx100v2_switch_02.ogg', .2)],
    'hurt':      [('sfx_breaking_and_falling', 'bfh1_hit_02.ogg', .6)],
    # Treffer
    'hit':       [('sfx_breaking_and_falling', 'bfh1_metal_hit_01.ogg', .2), ('sfx_breaking_and_falling', 'bfh1_metal_hit_04.ogg', .25),
                  ('sfx_breaking_and_falling', 'bfh1_metal_hit_06.ogg', .25)],
    'clang':     [('sfx_100_v2', 'sfx100v2_metal_hit_01.ogg', .6), ('sfx_breaking_and_falling', 'bfh1_metal_hit_02.ogg', .45)],
    'glass':     [('sfx_breaking_and_falling', 'bfh1_glass_breaking_01.ogg', .9), ('sfx_breaking_and_falling', 'bfh1_glass_breaking_02.ogg', .9)],
    # Explosionen
    'boom':      [('25-CC0-bang-sfx', 'bang_04.ogg', .8), ('25-CC0-bang-sfx', 'bang_09.ogg', .8), ('sci-fi-sfx', 'explosion_02.ogg', .9)],
    'explosion': [('sci-fi-sfx', 'explosion_01.ogg', 1.6), ('100-CC0-SFX_0', 'explosion.ogg', .6), ('25-CC0-bang-sfx', 'cannon_02.ogg', 1.4)],
    # Gegnerangriffe
    'laser':     [('Digital_SFX_Set', 'laser6.mp3', .45), ('Digital_SFX_Set', 'laser9.mp3', .45), ('sci-fi-sfx', 'retro_laser_01.ogg', .4)],
    'laserhi':   [('Digital_SFX_Set', 'laser7.mp3', .4), ('Digital_SFX_Set', 'laser8.mp3', .4)],
    'laserheavy':[('Digital_SFX_Set', 'laser5.mp3', .6), ('Digital_SFX_Set', 'laser3.mp3', .6)],
    'bullet':    [('25-CC0-bang-sfx', 'cannon_04.ogg', .45), ('25-CC0-bang-sfx', 'cannon_05.ogg', .45), ('25-CC0-bang-sfx', 'shot_02.ogg', .35)],
    'plasma':    [('Digital_SFX_Set', 'phaserDown2.mp3', .3), ('Digital_SFX_Set', 'phaserDown3.mp3', .4)],
    'zap':       [('Digital_SFX_Set', 'zap1.mp3', .6), ('Digital_SFX_Set', 'zap2.mp3', .6)],
}


def ff(*args):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *args], check=True)


def import_samples(src):
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob('*.mp3'):
        f.unlink()
    for name, items in SOURCES.items():
        for i, (pack, file, maxlen) in enumerate(items, 1):
            s = src / pack / file
            if not s.exists():
                hits = list((src / pack).rglob(file))
                if not hits:
                    sys.exit(f'Fehlt: {pack}/{file}')
                s = hits[0]
            fade = min(0.08, maxlen * 0.3)
            chain = (f'silenceremove=start_periods=1:start_threshold=-50dB,atrim=0:{maxlen},'
                     f'afade=t=out:st={maxlen - fade:.3f}:d={fade:.3f},'
                     'areverse,silenceremove=start_periods=1:start_threshold=-60dB,areverse')
            tmp = OUT / f'_{name}_{i}.wav'
            ff('-i', str(s), '-af', chain, '-ac', '1', '-ar', '44100', str(tmp))
            peak = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(tmp), '-af', 'volumedetect', '-f', 'null', '-'],
                                  capture_output=True, text=True).stderr
            mx = float(peak.split('max_volume:')[1].split('dB')[0])
            ff('-i', str(tmp), '-af', f'volume={-1 - mx:.2f}dB', '-c:a', 'libmp3lame', '-q:a', '4', str(OUT / f'{name}_{i}.mp3'))
            tmp.unlink()
        print(f'{name:11} {len(items)} Variante(n)')


def build_bank():
    files = sorted(OUT.glob('*.mp3'))
    bank = {f.stem: base64.b64encode(f.read_bytes()).decode() for f in files}
    js = ('// Automatisch erzeugt von tools/sfx_build.py – nicht von Hand bearbeiten.\n'
          '// Quellen: CC0 (OpenGameArt: rubberduck, Kenney), Details in audio/sfx/README.md\n'
          'window.SFX_BANK=' + json.dumps(bank, separators=(',', ':')) + ';\n')
    (OUT / 'bank.js').write_text(js)
    kb = sum(f.stat().st_size for f in files) / 1024
    print(f'bank.js: {len(files)} Samples, {kb:.0f} KB MP3 → {len(js) / 1024:.0f} KB')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--src', type=pathlib.Path, help='Ordner mit den entpackten CC0-Rohpaketen (Import)')
    a = ap.parse_args()
    if a.src:
        import_samples(a.src.expanduser())
    build_bank()
