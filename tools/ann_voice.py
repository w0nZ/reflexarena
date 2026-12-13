#!/usr/bin/env python3
"""Erzeugt die Ansager-Aufnahmen in audio/ann/ mit Kokoro TTS (hexgrad/Kokoro-82M, Apache 2.0) + ffmpeg-Effekten.

Quelle der Ansagen ist die Tabelle `EV` in index.html (Key → [Priorität, Kategorie, Text|[Varianten]]) plus die Zahlen
n1…n50. Dateinamen wie im Spiel erwartet: <key>.mp3, Varianten <key>_2.mp3 … Am Ende wird audio/ann/manifest.js
über tools/ann_manifest.py neu geschrieben.

Setup (einmalig, Python 3.10–3.12):
    brew install python@3.12 ffmpeg espeak-ng
    python3.12 -m venv .venv-voice && .venv-voice/bin/pip install kokoro soundfile

Aufruf:
    .venv-voice/bin/python tools/ann_voice.py                  # fehlende Dateien erzeugen
    .venv-voice/bin/python tools/ann_voice.py --force          # alles neu
    .venv-voice/bin/python tools/ann_voice.py --only double,triple --force
    .venv-voice/bin/python tools/ann_voice.py --role system
"""
import argparse, json, pathlib, re, shutil, subprocess, sys, tempfile

# ---------------- Einstellungen ----------------
ROLES = {                       # Stimme (Kokoro-Voicepack oder Mischung [(name, anteil), …]), Tempo, Effekt-Preset
    'hype':   dict(voice='af_bella', speed=1.0, preset='arena'),
    'system': dict(voice='af_bella', speed=1.0, preset='arena'),   # eigene System-Stimme: z. B. af_nicole + 'system'
}
SYSTEM_CATS = {'warn'}                                   # Kategorien aus EV, die die System-Rolle nutzen
SYSTEM_KEYS = {'systemsonline'}                          # einzelne Keys zusätzlich (plus alle newenemy*)
TARGET = dict(I=-14, TP=-1.5)                            # Lautheit (LUFS) und Spitzenpegel (dBTP)


def pitch(semi, sr=24000):
    """Tonhöhe verschieben ohne Tempoänderung (ffmpeg ohne rubberband: asetrate + atempo)."""
    f = 2 ** (semi / 12)
    return f'asetrate={sr * f:.0f},aresample={sr},atempo={1 / f:.5f}'


PRESETS = {
    'roh': [],
    'arena': [pitch(-1.5), 'highpass=f=100', 'equalizer=f=4000:t=q:w=1:g=4',
              'acompressor=threshold=-22dB:ratio=6:attack=4:release=90:makeup=5',
              'chorus=0.8:0.9:28:0.18:0.25:1.5', 'aecho=0.85:0.85:38|61|83:0.18|0.12|0.08'],
    'system': [pitch(-1), 'highpass=f=280', 'lowpass=f=4200', 'equalizer=f=1800:t=q:w=1.2:g=5',
               'acompressor=threshold=-22dB:ratio=5:attack=4:release=90:makeup=4',
               'flanger=delay=1.5:depth=2:regen=15:width=60:speed=0.35',
               'chorus=0.7:0.9:18|31:0.3|0.25:0.4|0.55:1.5|2.2', 'aecho=0.9:0.9:24:0.07'],
}
TRIM_START = 'silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02'
TRIM_END = 'areverse,silenceremove=start_periods=1:start_threshold=-55dB:start_silence=0.03,areverse'
# ------------------------------------------------

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'audio' / 'ann'


def load_events():
    """EV aus index.html lesen → [(key, kategorie, [texte])]."""
    html = (ROOT / 'index.html').read_text(encoding='utf-8')
    block = html[html.index('const EV={'):html.index("for(let i=1;i<=50;i++)EV['n'+i]")]
    ev = []
    for key, _pri, cat, txt in re.findall(r"(\w+):\[(\d),'(\w+)',(\[[^\]]*\]|'[^']*')\]", block):
        ev.append((key, cat, re.findall(r"'([^']*)'", txt)))
    m = re.search(r"for\(let i=1;i<=(\d+);i\+\+\)EV\['n'\+i\]=\[\d,'(\w+)'", html)
    ev += [(f'n{i}', m.group(2), [str(i)]) for i in range(1, int(m.group(1)) + 1)]
    return ev


def role_of(key, cat):
    return 'system' if cat in SYSTEM_CATS or key in SYSTEM_KEYS or key.startswith('newenemy') else 'hype'


def spoken(key, text, role):
    """Satzzeichen für die Betonung: Hype-Rufe mit „!“, Systemmeldungen mit „.“, Zahlen ohne."""
    if key.startswith('n') and text.isdigit() or text[-1:] in '.!?':
        return text
    return text + ('!' if role == 'hype' else '.')


def run(cmd):
    subprocess.run(cmd, check=True)


def lufs(f):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'ebur128', '-f', 'null', '-'],
                       capture_output=True, text=True)
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr)[-1])


def render(wav, preset, dst):
    """Stille am Anfang abschneiden → Effekte → Stille am Ende → Lautheit auf TARGET (Verstärkung + Limiter, ±0,5 LU)."""
    mid = wav + '.fx.wav'
    run(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-af', ','.join([TRIM_START] + PRESETS[preset] + [TRIM_END]),
         '-ar', '44100', '-ac', '1', mid])
    gain, cur = 0.0, mid
    for _ in range(3):
        m = lufs(cur)
        if abs(m - TARGET['I']) <= 0.5:
            break
        gain += TARGET['I'] - m
        cur = wav + '.norm.wav'
        lim = 10 ** (TARGET['TP'] / 20)
        run(['ffmpeg', '-v', 'error', '-y', '-i', mid, '-af',
             f'volume={gain:.2f}dB,alimiter=limit={lim:.4f}:attack=2:release=40:level=false', '-ar', '44100', cur])
    run(['ffmpeg', '-v', 'error', '-y', '-i', cur, '-ar', '44100', '-ac', '1', '-c:a', 'libmp3lame', '-q:a', '2', str(dst)])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--only', help='nur diese Keys (kommagetrennt)')
    ap.add_argument('--role', choices=ROLES, help='nur diese Rolle')
    ap.add_argument('--force', action='store_true', help='vorhandene Dateien überschreiben (Standard: überspringen)')
    a = ap.parse_args()
    for tool in ('ffmpeg', 'espeak-ng'):
        if not shutil.which(tool):
            sys.exit(f'{tool} fehlt – brew install {tool}')

    # Kokoro nutzt espeak-ng für unbekannte Wörter; die mitgelieferten Daten fehlen unter macOS → brew-Version
    import espeakng_loader
    prefix = subprocess.run(['brew', '--prefix', 'espeak-ng'], capture_output=True, text=True).stdout.strip()
    if prefix:
        espeakng_loader.get_library_path = lambda: f'{prefix}/lib/libespeak-ng.dylib'
        espeakng_loader.get_data_path = lambda: f'{prefix}/share/espeak-ng-data'
    import numpy as np, soundfile as sf
    from kokoro import KPipeline

    only = set(a.only.split(',')) if a.only else None
    jobs = []
    for key, cat, texts in load_events():
        role = role_of(key, cat)
        if (only and key not in only) or (a.role and role != a.role):
            continue
        for i, text in enumerate(texts):
            dst = OUT / (f'{key}.mp3' if i == 0 else f'{key}_{i + 1}.mp3')
            if dst.exists() and not a.force:
                continue
            jobs.append((key, role, text, dst))
    if only and not any(j[0] in only for j in jobs) and not a.force:
        print('Hinweis: Datei existiert schon – mit --force überschreiben.')
    print(f'{len(jobs)} Dateien zu erzeugen')
    if not jobs:
        return

    pipe = KPipeline(lang_code='a', repo_id='hexgrad/Kokoro-82M')
    packs = {}

    def pack(v):
        if isinstance(v, str):
            return v
        k = json.dumps(v)
        if k not in packs:
            packs[k] = sum(pipe.load_voice(n) * w for n, w in v)
        return packs[k]

    tmp = tempfile.mkdtemp()
    for n, (key, role, text, dst) in enumerate(jobs, 1):
        r = ROLES[role]
        audio = np.concatenate([x.audio.numpy() for x in pipe(spoken(key, text, role), voice=pack(r['voice']), speed=r['speed'])])
        wav = f'{tmp}/{dst.stem}.wav'
        sf.write(wav, audio, 24000)
        render(wav, r['preset'], dst)
        print(f'[{n}/{len(jobs)}] {dst.name:24} {role:6} „{text}“')
    shutil.rmtree(tmp, ignore_errors=True)
    run([sys.executable, str(ROOT / 'tools' / 'ann_manifest.py')])


if __name__ == '__main__':
    main()
