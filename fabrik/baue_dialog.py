# -*- coding: utf-8 -*-
"""Dialog-Video: jede Figur spricht mit eigener Stimme, ein Bild pro Satz.

python3 baue_dialog.py <dialog.json> <takes-ordner> <bilder-ordner> <NAME>

takes-ordner: <id>_0.wav, <id>_1.wav, ... (mehrere Aufnahmen je Satz, z. B. aus Chatterbox).
Das Skript hoert jede Aufnahme mit Whisper ab, nimmt die, die am genauesten den Text trifft,
schneidet Nachgeraeusche ab und holt echte Wortzeiten fuer die Untertitel.
Ergebnis: fertig/<NAME>.mp4
"""
import json, sys, os, re, subprocess, wave, shutil, difflib
import numpy as np
from faster_whisper import WhisperModel

H = os.path.dirname(os.path.abspath(__file__))
F = '/tmp/claude-0/-home-user-WebWerk-Design/21ce08ea-274b-522f-8718-d96f1cd65571/scratchpad/film'
V = json.load(open(sys.argv[1], encoding='utf-8'))
TK, BI, NAME = os.path.abspath(sys.argv[2]), os.path.abspath(sys.argv[3]), sys.argv[4]
A = f'{H}/heute/{NAME}'; os.makedirs(A, exist_ok=True); os.makedirs(f'{H}/fertig', exist_ok=True)
SR = 48000
sh = lambda c: subprocess.run(c, shell=True, check=True)


def lade(pfad, sr=SR):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', pfad, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def schreibe(pfad, a, sr=SR, kanaele=1):
    with wave.open(pfad, 'wb') as f:
        f.setnchannels(kanaele); f.setsampwidth(2); f.setframerate(sr)
        f.writeframes((np.clip(a, -1, 1) * 32767).astype('<i2').tobytes())


norm = lambda s: re.sub(r'[^a-zäöüß0-9 ]', '', s.lower().replace('-', ' '))
ZAHLWORT = {'100': 'hundert', '30': 'dreißig', '36000': 'sechsunddreißigtausend', '117000': 'hundertsiebzehntausend', '7': 'sieben', 'etf': 'e t f'}


def vergleich(text, gehoert):
    g = ' '.join(ZAHLWORT.get(w.replace('.', ''), w) for w in norm(gehoert).split())
    return difflib.SequenceMatcher(None, norm(text).split(), g.split()).ratio()


# 1) Beste Aufnahme je Satz waehlen, sauber schneiden, Wortzeiten holen
whisper = WhisperModel('small', device='cpu', compute_type='int8')
zeilen = [z for z in V['zeilen'] if 'id' in z]
bericht = []
for z in zeilen:
    kand = sorted(f for f in os.listdir(TK) if re.fullmatch(rf"{z['id']}_\d+\.wav", f))
    best = None
    for f in kand:
        y = lade(f'{TK}/{f}', 16000)
        seg, _ = whisper.transcribe(y, language='de', word_timestamps=True, beam_size=5)
        worte = [w for s in seg for w in s.words]
        gehoert = ' '.join(w.word.strip() for w in worte)
        r = vergleich(z.get('sprich', z['text']), gehoert)
        # lange Pausen mitten im Satz kosten Punkte (klingt abgehackt)
        luecke = max([b.start - a.end for a, b in zip(worte, worte[1:])] or [0])
        punkte = r - max(0, luecke - 0.7) * 0.3
        bericht.append(f"  {f}: {r:.2f} Luecke {luecke:.2f}s | {gehoert}")
        if best is None or punkte > best[0]:
            best = (punkte, f, worte, gehoert)
    z['take'], z['gehoert'], z['treffer'] = best[1], best[3], round(best[0], 2)
    worte = best[2]
    a = lade(f"{TK}/{best[1]}")
    anf = max(0, worte[0].start - 0.08); ende = min(len(a) / SR, worte[-1].end + 0.22)   # Nachgeraeusche weg
    a = a[int(anf * SR):int(ende * SR)]
    a *= np.clip(np.arange(len(a)) / (0.01 * SR), 0, 1) * np.clip((len(a) - np.arange(len(a))) / (0.06 * SR), 0, 1)
    schreibe(f"{A}/r{z['id']}.wav", a)
    # Aeltere Figuren: Stimme etwas tiefer und ruhiger (gleiche Person, 30 Jahre spaeter)
    # Tonhoehe je Figur (macht die zwei Stimmen klar unterscheidbar), Aeltere: tiefer und etwas langsamer
    ton = V.get('tonhoehe', {}).get(z['wer'], 1.0) * (0.93 if z.get('alt') else 1.0)
    tempo = V.get('tempo', 1.0) * (0.97 if z.get('alt') else 1.0)
    tief = f"rubberband=pitch={ton:.3f}:tempo={tempo:.3f}:pitchq=quality," if abs(ton - 1) > 0.005 or abs(tempo - 1) > 0.005 else ''
    sh(f"ffmpeg -v error -y -i {A}/r{z['id']}.wav -af '{tief}highpass=f=75,equalizer=f=250:t=q:w=1:g=-2,"
       f"equalizer=f=3500:t=q:w=1.2:g=2,acompressor=threshold=-22dB:ratio=3:attack=4:release=110:makeup=2' "
       f"-ar {SR} -ac 1 {A}/v{z['id']}.wav")
    dehnung = 1 / tempo
    # Wortzeiten auf die Woerter des Drehbuchs abbilden
    sw = z['text'].split(); hw = [norm(w.word) for w in worte]
    st = [None] * len(sw)
    sm = difflib.SequenceMatcher(None, [norm(w) for w in sw], hw)
    for blk in sm.get_matching_blocks():
        for i in range(blk.size): st[blk.a + i] = (worte[blk.b + i].start - anf) * dehnung
    bekannt = [(i, t) for i, t in enumerate(st) if t is not None] or [(0, 0.0)]
    d = len(lade(f"{A}/v{z['id']}.wav")) / SR
    if bekannt[-1][0] != len(sw) - 1: bekannt.append((len(sw) - 1, max(bekannt[-1][1] + 0.2, d - 0.4)))
    if bekannt[0][0] != 0: bekannt.insert(0, (0, 0.0))
    xi, yi = zip(*bekannt)
    z['wz'] = [float(np.interp(i, xi, yi)) for i in range(len(sw))]
    z['dauer'] = d
print('\n'.join(bericht))

# 2) Zeitleiste
zeit = 0.35; teile = []; SZ = []; W = []; karten = []
pink = [p.lower() for p in V.get('pink', [])]
for z in V['zeilen']:
    if 'karte' in z:
        karten.append(dict(t=round(zeit, 3), d=z['dauer'], text=z['karte']))
        SZ.append(dict(t=round(zeit, 3), karte=z['karte']))
        zeit += z['dauer']; continue
    a = lade(f"{A}/v{z['id']}.wav")
    teile.append((zeit, a))
    zahl = dict(z['zahl']) if z.get('zahl') else None
    if zahl and 'ab' in zahl:   # Hochzaehlen startet, wenn das Wort gesprochen wird
        i = next(i for i, w in enumerate(z['text'].split()) if zahl['ab'] in w.lower())
        zahl['ab'] = round(z['wz'][i], 3)
    SZ.append(dict(t=round(zeit, 3), id=z['id'], bild=z['bild'], fokus=z['fokus'], zoom=z['zoom'], name=z['name'],
                   farbe=V['farben'][z['wer']], zahl=zahl, klein=z.get('klein', '')))
    for w, tw in zip(z['text'].split(), z['wz']):
        W.append(dict(t=round(zeit + tw, 3), w=w, s=len(SZ) - 1, p=any(p in w.lower() for p in pink)))
    zeit += z['dauer'] + 0.28
D = round(zeit + 1.6, 2)
N = int(D * SR)
stimme = np.zeros(N, np.float32)
for t0, a in teile: stimme[int(t0 * SR):int(t0 * SR) + len(a)] += a[:N - int(t0 * SR)]
schreibe(f'{A}/stimme_roh.wav', stimme)
# leichter Raum, damit es nicht nach Kabine klingt, dann Lautheit
sh(f"ffmpeg -v error -y -i {A}/stimme_roh.wav -af 'aecho=0.8:0.6:28|47:0.10|0.06,loudnorm=I=-15:TP=-1.5' -ar {SR} -ac 1 {A}/stimme.wav")

# 3) Musik: warme Flaeche + Marimba, Dur. Bei der Zeitsprung-Karte bricht sie ab (Stille + Whoosh), danach weiter.
ts = np.arange(N) / SR; mu = np.zeros(N, np.float32)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
AK = [[48, 55, 64, 71], [53, 57, 64, 69], [57, 60, 67, 71], [55, 59, 62, 69]]
schlag = 60 / 92; takt = 4 * schlag
for i in range(int(D / takt) + 1):
    a0 = i * takt; ak = AK[i % 4]
    s = (ts >= a0) & (ts < a0 + takt + 1.5); tt = ts[s] - a0
    hull = np.clip(tt / 0.9, 0, 1) * np.clip((takt + 1.5 - tt) / 1.4, 0, 1)
    for mn in ak:
        f0 = hz(mn); mu[s] += 0.028 * hull * (np.sin(2 * np.pi * f0 * tt) + 0.3 * np.sin(2 * np.pi * f0 * 2.003 * tt))
    s2 = (ts >= a0) & (ts < a0 + 1.6); t2 = ts[s2] - a0; mu[s2] += 0.09 * np.exp(-t2 * 3) * np.sin(2 * np.pi * hz(ak[0] - 24) * t2)
    for j in range(8):
        on = a0 + j * schlag / 2; s3 = (ts >= on) & (ts < on + 0.6); t3 = ts[s3] - on
        f0 = hz([ak[0] + 12, ak[2] + 12, ak[1] + 12, ak[3] + 12][j % 4])
        mu[s3] += 0.03 * np.exp(-t3 * 9) * (np.sin(2 * np.pi * f0 * t3) + 0.2 * np.sin(2 * np.pi * f0 * 4 * t3)) * np.clip(t3 / 0.004, 0, 1)
huell = np.clip(ts / 1.0, 0, 1) * np.clip((D - ts) / 1.2, 0, 1)
fx = np.zeros(N, np.float32); rng = np.random.default_rng(3)
for k in karten:
    t0, d = k['t'], k['d']
    huell *= 1 - np.clip(1 - np.abs(ts - (t0 + d / 2)) / (d / 2 + 0.25), 0, 1) ** 0.5 * 0.92   # Musik weg
    s = (ts >= t0 - 0.35) & (ts < t0 + 0.6); tt = ts[s] - (t0 - 0.35)
    rausch = rng.standard_normal(s.sum()).astype(np.float32)
    rausch = np.convolve(rausch, np.ones(18) / 18, 'same')                                       # weicher Whoosh
    fx[s] += 0.5 * rausch * np.sin(np.pi * np.clip(tt / 0.95, 0, 1)) ** 2
    s = (ts >= t0) & (ts < t0 + 1.4); tt = ts[s] - t0
    fx[s] += 0.35 * np.exp(-tt * 3.2) * np.sin(2 * np.pi * (55 + 40 * np.exp(-tt * 8)) * tt)       # tiefer Schlag
    for j in range(3):                                                                                # Uhr-Ticken
        on = t0 + 0.35 + j * 0.33; s = (ts >= on) & (ts < on + 0.05); tt = ts[s] - on
        fx[s] += 0.12 * np.exp(-tt * 120) * np.sin(2 * np.pi * 2400 * tt)
mu *= huell
for sz in SZ[1:]:                                                                                     # leiser Schnitt-Klick
    if 'karte' in sz: continue
    s = (ts >= sz['t'] - 0.03) & (ts < sz['t'] + 0.2); tt = ts[s] - sz['t'] + 0.03
    fx[s] += 0.04 * np.exp(-tt * 20) * np.sin(2 * np.pi * (200 + 400 * np.exp(-tt * 30)) * tt)
m = mu / max(1e-6, np.abs(mu).max()) * 0.9
schreibe(f'{A}/musik.wav', m); schreibe(f'{A}/fx.wav', fx / max(1e-6, np.abs(fx).max()) * 0.8)
sh(f"ffmpeg -v error -y -i {A}/stimme.wav -i {A}/musik.wav -i {A}/fx.wav -filter_complex "
   f"\"[0:a]apad,asplit=2[v][sc];[1:a]volume=-17dB[m0];[m0][sc]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=350[m];"
   f"[2:a]volume=-9dB[x];[v][m][x]amix=inputs=3:duration=first:normalize=0,atrim=0:{D},"
   f"afade=t=out:st={D - 1.0:.2f}:d=1.0,loudnorm=I=-14:TP=-1.0\" -ar {SR} -ac 2 {A}/ton.wav")

# 4) Seite rendern
for b in sorted({z['bild'] for z in zeilen}): shutil.copy(f'{BI}/{b}.jpg', f'{A}/b{b}.jpg')
# Sprechende Gesichter (optional): MUND=<ordner> mit <id>.mp4 und boxen.json (aus SadTalker)
MU = os.environ.get('MUND')
if MU and os.path.exists(f'{MU}/boxen.json'):
    boxen = json.load(open(f'{MU}/boxen.json'))
    for sz in SZ:
        i = sz.get('id')
        if i in boxen and os.path.exists(f'{MU}/{i}.mp4'):
            bx = boxen[i]; d = f'{A}/m{i}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
            sh(f"ffmpeg -v error -y -i {MU}/{i}.mp4 -vf 'fps=30,scale={bx['s']}:{bx['s']}' -q:v 2 {d}/%04d.jpg")
            sz['mund'] = dict(x=bx['x'], y=bx['y'], s=bx['s'], n=len(os.listdir(d)))
Z = dict(D=D, akz=V['akzent'], hook=V.get('hook', ''), cta=V.get('cta', ''), fuss=V.get('fuss', ''), W=W, S=SZ)
open(f'{A}/seite.html', 'w', encoding='utf-8').write(
    open(f'{H}/vorlage_dialog.html', encoding='utf-8').read().replace('__Z__', json.dumps(Z, ensure_ascii=False)))
json.dump([{k: z[k] for k in ('id', 'take', 'treffer', 'gehoert')} for z in zeilen],
          open(f'{A}/auswahl.json', 'w'), ensure_ascii=False, indent=1)
sh(f"cd {F}/eps && node dreh.js {A} render >/dev/null")
out = f'{H}/fertig/{NAME}.mp4'
sh(f"ffmpeg -v error -y -i {A}/stumm.mp4 -i {A}/ton.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart {out}")
print(f'{out}  {D:.1f} s')
