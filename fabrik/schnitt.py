# -*- coding: utf-8 -*-
"""Agent 3+4 – Animation und Schnitt: Stimme (Piper), Musik, Seite, Rendern, fertiges MP4 nach fabrik/fertig/.
python3 fabrik/schnitt.py"""
import json, os, re, subprocess, wave, numpy as np, datetime
H = os.path.dirname(os.path.abspath(__file__)); A = f'{H}/heute'; SR = 48000
F = '/tmp/claude-0/-home-user-WebWerk-Design/21ce08ea-274b-522f-8718-d96f1cd65571/scratchpad/film'
sh = lambda c: subprocess.run(c, shell=True, check=True)
import sys
D0 = json.load(open(f'{A}/daten.json')); SK = json.load(open(sys.argv[1] if len(sys.argv) > 1 else f'{A}/skript.json'))
NAME = sys.argv[2] if len(sys.argv) > 2 else D0['datum'] + '-boerse'
A = f'{H}/heute/{NAME}'; os.makedirs(A, exist_ok=True)
zeit = 0.3; teile = []; worte = []; S = []
for k, s in enumerate(SK['saetze']):
    open(f'{A}/s.txt', 'w').write(s.get('sprich', s['text']))
    sh(f"{F}/stimme/venv/bin/piper --model {F}/stimme/modelle/de_DE-thorsten-high.onnx --length_scale 0.9 --output_file {A}/s{k}.wav < {A}/s.txt 2>/dev/null")
    sh(f"ffmpeg -v error -y -i {A}/s{k}.wav -af 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse' -ar {SR} -ac 1 {A}/t{k}.wav")
    with wave.open(f'{A}/t{k}.wav') as f: a = np.frombuffer(f.readframes(f.getnframes()), '<i2').astype(float) / 32768
    d = len(a) / SR; w = s['text'].split(); g = np.array([len(re.sub(r'\W', '', x)) + 2 for x in w], float); g /= g.sum(); acc = 0
    S.append(dict(t=round(zeit, 3), szene=s['szene'], k=s.get('k')))
    for x, gg in zip(w, g): worte.append(dict(t=round(zeit + acc * d, 3), w=x)); acc += gg
    teile += [a, np.zeros(int(0.22 * SR))]; zeit += d + 0.22
D = round(zeit + 1.0, 2)
roh = np.concatenate([np.zeros(int(0.3 * SR))] + teile)
with wave.open(f'{A}/roh.wav', 'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(roh, -1, 1) * 32767).astype('<i2').tobytes())
sh(f"ffmpeg -v error -y -i {A}/roh.wav -af 'highpass=f=80,acompressor=threshold=-20dB:ratio=3:makeup=3,loudnorm=I=-15:TP=-1.5' -ar {SR} {A}/stimme.wav")
# ruhiger, treibender Beat
N = int(D * SR); ts = np.arange(N) / SR; m = np.zeros(N); b = 60 / 104
for i in range(int(D / b) + 1):
    s = (ts >= i * b) & (ts < i * b + 0.3); tt = ts[s] - i * b; m[s] += 0.5 * np.exp(-tt * 12) * np.sin(2 * np.pi * (50 + 60 * np.exp(-tt * 30)) * tt)
    s = (ts >= i * b + b / 2) & (ts < i * b + b / 2 + 0.03); m[s] += 0.06 * np.random.uniform(-1, 1, s.sum())
for i in range(int(D / (8 * b)) + 1):
    for fr in ([110, 164.8, 220, 261.6] if i % 2 == 0 else [98, 146.8, 196, 246.9]):
        s = (ts >= i * 8 * b) & (ts < (i + 1) * 8 * b); tt = ts[s] - i * 8 * b; m[s] += 0.05 * np.sin(2 * np.pi * fr * tt) * np.clip(tt / 0.6, 0, 1)
m *= np.clip((D - ts) / 0.8, 0, 1); m /= np.abs(m).max()
with wave.open(f'{A}/musik.wav', 'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((m * 0.9 * 32767).astype('<i2').tobytes())
sh(f"ffmpeg -v error -y -i {A}/stimme.wav -i {A}/musik.wav -filter_complex \"[0:a]apad[v];[1:a]volume=-20dB[m];[v][m]amix=inputs=2:duration=longest:normalize=0,atrim=0:{D},loudnorm=I=-14:TP=-1\" -ar {SR} -ac 2 {A}/ton.wav")
hook = next((k for k in D0['kurse'] if k['symbol'] == SK['saetze'][0].get('wert')), D0['groesste_bewegung'][0])
dt = datetime.date.fromisoformat(D0['datum'])
Z = dict(D=D, S=S, W=worte, kurse=D0['kurse'], top=D0['groesste_bewegung'][1:3] if len(D0['groesste_bewegung']) > 2 else D0['groesste_bewegung'],
         hook=hook, ohne_kurse=SK.get('ohne_kurse', False), kopf=SK.get('kopf', 'BÖRSE HEUTE'), datum='' if SK.get('ohne_kurse') else dt.strftime('%d.%m.%Y') + ' · Stand ' + D0.get('stand', ''))
open(f'{A}/seite.html', 'w').write(open(f'{H}/vorlage.html').read().replace('__Z__', json.dumps(Z, ensure_ascii=False)))
sh(f"cd {F}/eps && node dreh.js {A} render >/dev/null")
os.makedirs(f'{H}/fertig', exist_ok=True); out = f"{H}/fertig/{NAME}.mp4"
sh(f"ffmpeg -v error -y -i {A}/stumm.mp4 -i {A}/ton.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart {out}")
print('FERTIG', out, D, 's')
