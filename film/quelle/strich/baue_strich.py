# -*- coding: utf-8 -*-
"""Strichmaennchen-Geschichte: Stimmen (Piper, 3 Sprecher), Zeitplan, Musik, Effekte, seite.html.
python3 baue_strich.py <geschichte.json> <ordner>   ->  <ordner>/seite.html, ton.wav (dann dreh.js render)"""
import json, sys, os, subprocess, wave, re, numpy as np
G = json.load(open(sys.argv[1])); A = os.path.abspath(sys.argv[2]); os.makedirs(A, exist_ok=True)
F = '/tmp/claude-0/-home-user-WebWerk-Design/21ce08ea-274b-522f-8718-d96f1cd65571/scratchpad/film'
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000
STIMMEN = {  # Modell, Sprechtempo, Tonhoehe (rubberband; >1 = hoeher, Formanten wandern mit -> kindlich)
    'lehrer': ('karlsson-low', 0.82, 0.93),
    'ben':    ('thorsten-medium', 0.92, 1.30),
    'opa':    ('pavoque-low', 1.02, 0.86)}
sh = lambda c: subprocess.run(c, shell=True, check=True)

def lies(p):
    w = wave.open(p); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return x.reshape(-1, w.getnchannels()).mean(1) if w.getnchannels() > 1 else x

def schreib(p, x):
    x = np.clip(x, -1, 1); w = wave.open(p, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close()

# 1) Stimmen je Satz
t = 0.35; beats = []; spur = []
for k, b in enumerate(G['beats']):
    if not b.get('wer'):
        beats.append(dict(b, t0=t, t1=t + b['pause'])); t += b['pause']; continue
    m, ls, pt = STIMMEN[b['wer']]
    open(f'{A}/s.txt', 'w').write(b['text'])
    sh(f"{F}/stimme/venv/bin/piper --model {F}/stimme/modelle/de_DE-{m}.onnx --length_scale {ls} --output_file {A}/r{k}.wav < {A}/s.txt 2>/dev/null")
    sh(f"ffmpeg -v error -y -i {A}/r{k}.wav -af 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
       f"aresample={SR},rubberband=pitch={pt},highpass=f=90,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=2' -ar {SR} -ac 1 {A}/v{k}.wav")
    x = lies(f'{A}/v{k}.wav'); x /= max(1e-6, np.sqrt(np.mean(x**2))) / 0.11   # gleiche Lautheit je Sprecher
    d = len(x) / SR
    # Woerter: Zeit nach Buchstabenzahl verteilt (kein Spracherkenner verfuegbar)
    ws = b['text'].split(); L = np.array([len(re.sub(r'\W', '', w)) + 2 for w in ws], float); st = np.concatenate([[0], np.cumsum(L)[:-1]]) / L.sum() * d
    pink = [p.lower() for p in b.get('pink', [])]
    worte = [dict(w=w, t=round(t + s, 3), p=any(p in w.lower() for p in pink)) for w, s in zip(ws, st)]
    # Mundbewegung: Lautstaerke-Huellkurve mit 30 Bildern/s
    n = int(d * 30) + 1; env = [float(np.sqrt(np.mean(x[int(i / 30 * SR):int((i + 1) / 30 * SR)]**2 + 1e-9))) for i in range(n)]
    mx = max(env); env = [round(min(1, e / mx * 1.4), 2) for e in env]
    spur.append((t, x)); beats.append(dict(b, t0=round(t, 3), t1=round(t + d + 0.45, 3), worte=worte, env=env)); t += d + 0.45
D = round(t + 0.6, 2)

# 2) Musik: leise, traurig -> warm. Am | F | C | G, am Ende Dur-Akkord. Weiche Klavier-Toene + Streicherflaeche, ohne Rauschen.
N = int(D * SR); ts = np.arange(N) / SR; musik = np.zeros(N, np.float32)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
AK = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
taktl = 2.4
def fl(a, b, f): return np.clip((ts - a) / f, 0, 1) * np.clip((b - ts) / f, 0, 1)
klinik = next(b['t0'] for b in beats if b['shot'] == 'klinik_tuer'); schluss = beats[-2]['t0']
for i in range(int(D / taktl) + 1):
    a = i * taktl; ak = AK[i % 4] if a < schluss else [48, 52, 55, 60]
    seg = (ts >= a) & (ts < a + taktl + 1.2)
    for j, mn in enumerate(ak):                           # Klavier-Arpeggio (weich, gedaempft)
        on = a + j * taktl / 4; s = (ts >= on) & (ts < on + 2.5); tt = ts[s] - on
        musik[s] += 0.05 * np.exp(-tt * 2.2) * (np.sin(2 * np.pi * hz(mn + 12) * tt) + 0.3 * np.sin(4 * np.pi * hz(mn + 12) * tt)) * np.clip(tt / 0.01, 0, 1)
    tt = ts[seg] - a; hull = np.clip(tt / 0.8, 0, 1) * np.clip((taktl + 1.2 - tt) / 1.0, 0, 1)
    staerke = 0.025 + 0.035 * float(a >= klinik - 0.5)    # Streicher schwellen im Krankenhaus an
    for mn in ak:
        f = hz(mn); musik[seg] += staerke * hull * (np.sin(2 * np.pi * f * tt + 0.3 * np.sin(2 * np.pi * 5 * tt)) + 0.4 * np.sin(2 * np.pi * f * 2.003 * tt))
musik *= np.clip(ts / 1.0, 0, 1) * np.clip((D - ts) / 1.5, 0, 1)

# 3) Effekte (nur tonal): Pultschlag, Herzmonitor-Piepen, Ton bei Zwischentiteln
fx = np.zeros(N, np.float32)
def ton(on, f, d, v, abkl=6):
    s = (ts >= on) & (ts < on + d); tt = ts[s] - on; fx[s] += v * np.exp(-tt * abkl) * np.sin(2 * np.pi * f * tt) * np.clip(tt / 0.003, 0, 1)
for b in beats:
    if b.get('schlag'):
        on = b['t0'] - 0.05; ton(on, 55, 0.6, 0.9, 7); ton(on, 110, 0.3, 0.45, 14); ton(on, 1800, 0.03, 0.12, 120)
    if b.get('karte'): ton(b['t0'], hz(76), 1.2, 0.05, 3); ton(b['t0'] + 0.12, hz(81), 1.2, 0.04, 3)
    if b['shot'].startswith('klinik') or b['shot'] == 'lehrer_klinik':
        for k in range(int((b['t1'] - b['t0']) / 0.9) + 1): ton(b['t0'] + 0.2 + k * 0.9, 1046, 0.12, 0.035, 25)

stimme = np.zeros(N, np.float32)
for a, x in spur: i = int(a * SR); stimme[i:i + len(x)] += x[:N - i]
mix = stimme + musik * 0.55 + fx
schreib(f'{A}/roh.wav', mix / max(1e-6, np.abs(mix).max()) * 0.9)
sh(f"ffmpeg -v error -y -i {A}/roh.wav -af 'aecho=0.8:0.25:30:0.05,loudnorm=I=-14:TP=-1.0' -ar 48000 -ac 2 {A}/ton.wav")

Z = dict(D=D, titel=G['titel'], ende=G['ende'], beats=beats)
html = open(f'{H}/vorlage.html', encoding='utf-8').read().replace('__Z__', json.dumps(Z, ensure_ascii=False))
open(f'{A}/seite.html', 'w', encoding='utf-8').write(html)
print('Dauer', D, 's |', len([b for b in beats if b.get('wer')]), 'Saetze')
