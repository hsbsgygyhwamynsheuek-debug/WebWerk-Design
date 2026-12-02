# -*- coding: utf-8 -*-
"""Erklaervideo mit echten Fotos: ein Foto pro Satz, Stimme, ruhige Doku-Musik (keine Motivationsmusik).
python3 baue_foto.py <video.json> <bilderordner> <ausgabeordner>
Im Bilderordner liegen 0.jpg, 1.jpg, ... (1080x1920, je Satz). Ausgabe: seite.html + ton.wav (dann dreh.js render)."""
import json, sys, os, subprocess, wave, shutil, re, numpy as np
V = json.load(open(sys.argv[1], encoding='utf-8')); BI = os.path.abspath(sys.argv[2]); A = os.path.abspath(sys.argv[3]); os.makedirs(A, exist_ok=True)
F = '/tmp/claude-0/-home-user-WebWerk-Design/21ce08ea-274b-522f-8718-d96f1cd65571/scratchpad/film'
H = os.path.dirname(os.path.abspath(__file__)); SR = 48000
sh = lambda c: subprocess.run(c, shell=True, check=True)

# 1) Stimme Satz fuer Satz (exakte Satzzeiten)
teile = []; zeit = 0.25; worte = []; starts = []
for k, s in enumerate(V['saetze']):
    open(A + '/s.txt', 'w').write(s['text'])
    sh(f"{F}/stimme/venv/bin/piper --model {F}/stimme/modelle/de_DE-thorsten-medium.onnx --length_scale {V.get('tempo', 0.84)} --output_file {A}/s{k}.wav < {A}/s.txt 2>/dev/null")
    sh(f"ffmpeg -v error -y -i {A}/s{k}.wav -af 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse' -ar {SR} -ac 1 {A}/t{k}.wav")
    with wave.open(f'{A}/t{k}.wav') as f: a = np.frombuffer(f.readframes(f.getnframes()), '<i2').astype(float) / 32768
    d = len(a) / SR; w = s['text'].split(); gw = np.array([len(re.sub(r'\W', '', x)) + 2 for x in w], float); gw /= gw.sum(); acc = 0
    starts.append(zeit)
    for x in w: pass
    for x, g in zip(w, gw): worte.append({'t': round(zeit + acc * d, 3), 'w': x}); acc += g
    teile += [a, np.zeros(int(0.18 * SR))]; zeit += d + 0.18
D = round(zeit + 1.4, 2)
roh = np.concatenate([np.zeros(int(0.25 * SR))] + teile)
with wave.open(A + '/roh.wav', 'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(roh, -1, 1) * 32767).astype('<i2').tobytes())
sh(f"ffmpeg -v error -y -i {A}/roh.wav -af 'highpass=f=80,equalizer=f=3000:t=q:w=1.2:g=2,deesser=i=0.6,acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=3,loudnorm=I=-15:TP=-1.5' -ar {SR} -ac 1 {A}/stimme.wav")

# 2) Ruhige Doku-Musik: weiche Flaeche + leises Marimba-Arpeggio + sanfter Puls. Moll fuer Raetsel/Gefahr, Dur fuer Alltag.
N = int(D * SR); ts = np.arange(N) / SR; mu = np.zeros(N, np.float32)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
dur = V.get('stimmung', 'raetsel') == 'hell'
AK = [[57, 64, 67, 71], [53, 60, 64, 69], [48, 55, 59, 64], [55, 62, 65, 71]] if not dur else [[48, 55, 64, 71], [53, 57, 64, 69], [57, 60, 67, 71], [55, 59, 62, 69]]
bpm = 96; schlag = 60 / bpm; takt = 4 * schlag
for i in range(int(D / takt) + 1):
    a = i * takt; ak = AK[i % 4]
    s = (ts >= a) & (ts < a + takt + 1.5); tt = ts[s] - a; hull = np.clip(tt / 0.9, 0, 1) * np.clip((takt + 1.5 - tt) / 1.4, 0, 1)
    for mn in ak: f0 = hz(mn); mu[s] += 0.03 * hull * (np.sin(2 * np.pi * f0 * tt) + 0.35 * np.sin(2 * np.pi * f0 * 2.004 * tt + 0.4 * np.sin(2 * np.pi * 0.3 * tt)))
    s2 = (ts >= a) & (ts < a + 1.6); t2 = ts[s2] - a; mu[s2] += 0.10 * np.exp(-t2 * 3) * np.sin(2 * np.pi * hz(ak[0] - 24) * t2)   # tiefer Grundton
    for j in range(8):                                                                       # Marimba-Achtel
        on = a + j * schlag / 2; s3 = (ts >= on) & (ts < on + 0.6); t3 = ts[s3] - on; f0 = hz([ak[0] + 12, ak[2] + 12, ak[1] + 12, ak[3] + 12][j % 4])
        mu[s3] += 0.035 * np.exp(-t3 * 9) * (np.sin(2 * np.pi * f0 * t3) + 0.25 * np.sin(2 * np.pi * f0 * 4 * t3)) * np.clip(t3 / 0.004, 0, 1)
mu *= np.clip(ts / 1.2, 0, 1) * np.clip((D - ts) / 1.2, 0, 1)
fx = np.zeros(N, np.float32)
for st in starts[1:]:                                                                        # leiser, tonaler Schnitt-Ton
    s = (ts >= st - 0.02) & (ts < st + 0.25); tt = ts[s] - st + 0.02; fx[s] += 0.06 * np.exp(-tt * 18) * np.sin(2 * np.pi * (180 + 500 * np.exp(-tt * 30)) * tt)
m = mu + fx; m /= max(1e-6, np.abs(m).max())
with wave.open(A + '/musik.wav', 'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((m * 0.9 * 32767).astype('<i2').tobytes())
sh(f"ffmpeg -v error -y -i {A}/stimme.wav -i {A}/musik.wav -filter_complex \"[0:a]adelay=0,apad[v];[1:a]volume=-19dB[m];[v][m]amix=inputs=2:duration=longest:normalize=0,atrim=0:{D:.2f},afade=t=out:st={D - 0.9:.2f}:d=0.9,loudnorm=I=-14:TP=-1.0\" -ar 48000 -ac 2 {A}/ton.wav")

# 3) Seite: Fotos + Ueberschrift + Zahl + Wort-Untertitel
for k in range(len(V['saetze'])): shutil.copy(f'{BI}/{k}.jpg', f'{A}/b{k}.jpg')
pink = [p.lower() for p in V.get('pink', [])]
W = [dict(w, p=any(p in w['w'].lower() for p in pink)) for w in worte]
SZ = []
for k, s in enumerate(V['saetze']):
    z = None
    if s.get('typ') == 'zahl':
        if 'bis' in s: z = dict(von=s.get('von', 0), bis=s['bis'], nach=s.get('nach', ''))
        elif re.search(r'[0-9A-Za-z]', s.get('gross', '')) and s.get('gross') != '0': z = dict(text=s['gross'])
    SZ.append(dict(t=round(starts[k], 3), h=s.get('h', ''), z=z))
Z = dict(D=D, tag=V.get('tag', ''), cta=V.get('cta', ''), akz=V.get('akzent', '#ffd23f'), W=W, S=SZ)
open(f'{A}/seite.html', 'w', encoding='utf-8').write(open(f'{H}/vorlage_foto.html', encoding='utf-8').read().replace('__Z__', json.dumps(Z, ensure_ascii=False)))
print(f"{len(SZ)} Saetze, {D:.1f} s")
