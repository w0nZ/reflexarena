#!/usr/bin/env python3
"""Erzeugt audio/ann/manifest.js aus den Aufnahmen in audio/ann/.

Dateinamen: <key>.<ext> und Varianten <key>_2.<ext>, <key>_3.<ext> … (ext: mp3, ogg, wav, m4a).
Bekannte Keys stehen in audio/ann/README.md; unbekannte Dateien werden gemeldet, aber trotzdem eingetragen.
Das Spiel lädt manifest.js per <script> – funktioniert online und lokal (file://).
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIR = ROOT / 'audio' / 'ann'
EXTS = ('.mp3', '.ogg', '.wav', '.m4a')

known = set(re.findall(r"^\| `(\w+)` \|", (DIR / 'README.md').read_text(), re.M))
known |= {f'n{i}' for i in range(1, 51)}

files = {}
for f in sorted(DIR.iterdir()):
    if f.suffix.lower() not in EXTS:
        continue
    m = re.match(r'^(.+?)(?:_(\d+))?$', f.stem)
    key, idx = m.group(1), int(m.group(2) or 1)
    if f.stem in known or idx < 2:          # Keys wie countdown_3 sind selbst Keys, keine Varianten
        key, idx = f.stem, 1
    files.setdefault(key, []).append((idx, f'audio/ann/{f.name}'))

manifest = {k: [p for _, p in sorted(v)] for k, v in sorted(files.items())}
unknown = sorted(k for k in manifest if k not in known)
missing = sorted(k for k in known if k not in manifest and not re.fullmatch(r'n\d+', k))

(DIR / 'manifest.js').write_text(
    '// Automatisch erzeugt von tools/ann_manifest.py – nicht von Hand bearbeiten.\n'
    'window.ANN_FILES=' + json.dumps(manifest, ensure_ascii=False, indent=1) + ';\n')

print(f'{sum(len(v) for v in manifest.values())} Dateien für {len(manifest)} Ansagen eingetragen → audio/ann/manifest.js')
if unknown:
    print('⚠️  Unbekannte Namen (Tippfehler?):', ', '.join(unknown))
print(f'Noch ohne Aufnahme ({len(missing)}):', ', '.join(missing) if missing else '–')
sys.exit(0)
