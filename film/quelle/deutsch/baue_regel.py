# -*- coding: utf-8 -*-
"""Videos nach den 5 Viral-Regeln (siehe VIRAL-REGELN.md).
python3 baue_regel.py <video.json> <ordner>   -> <ordner>/bild/seite.html + ton_final.wav
video.json: {"tag":"TAG 1/30","tonart":..,"pink":[..],"saetze":[{"text":..,"typ":..,"h":..,"pill":..,"m":.., ...}]}
Jeder Satz bekommt ein eigenes Bild (Regel 3); Satzzeiten kommen direkt aus der Sprachausgabe."""
import json, sys, os, subprocess, wave, numpy as np
V = json.load(open(sys.argv[1], encoding='utf-8')); A = sys.argv[2]; os.makedirs(A, exist_ok=True)
F = '/tmp/claude-0/-home-user-WebWerk-Design/21ce08ea-274b-522f-8718-d96f1cd65571/scratchpad/film'
SR = 48000; teile = []; zeit = 0.0; worte = []; starts = []
for k, s in enumerate(V['saetze']):
    open(A+'/s.txt', 'w').write(s['text'])
    subprocess.run(f"{F}/stimme/venv/bin/piper --model {F}/stimme/modelle/de_DE-thorsten-medium.onnx --length_scale {V.get('tempo',0.8)} --output_file {A}/s{k}.wav < {A}/s.txt 2>/dev/null", shell=True, check=True)
    subprocess.run(f"ffmpeg -v error -y -i {A}/s{k}.wav -af 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse' -ar {SR} -ac 1 {A}/t{k}.wav", shell=True, check=True)
    with wave.open(f'{A}/t{k}.wav') as f: a = np.frombuffer(f.readframes(f.getnframes()), '<i2').astype(float)/32768
    d = len(a)/SR; w = s['text'].split(); g = np.array([len(x)+2 for x in w], float); g /= g.sum(); acc = 0
    starts.append(zeit)
    for x, gg in zip(w, g): worte.append({'t': round(zeit+acc*d, 3), 'w': x}); acc += gg
    teile += [a, np.zeros(int(0.12*SR))]; zeit += d + 0.12
dauer = zeit + 1.2
roh = np.concatenate(teile)
with wave.open(A+'/roh.wav', 'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((roh*32767).astype('<i2').tobytes())
subprocess.run(f"ffmpeg -v error -y -i {A}/roh.wav -af 'highpass=f=80,equalizer=f=3000:t=q:w=1.2:g=3,acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=3,aecho=0.8:0.3:25:0.06,loudnorm=I=-15:TP=-1.5' -ar 48000 {A}/stimme.wav", shell=True, check=True)
# Bilder: ein Satz = eine Szene
st = starts + [dauer]; sz = []
for k, s in enumerate(V['saetze']):
    d = {kk: vv for kk, vv in s.items() if kk != 'text'}; d.setdefault('pill', ''); d['dauer'] = round(st[k+1]-st[k], 3)
    sz.append(d)
sz[0]['dauer'] = round(st[1]-0.25, 3)
json.dump({"titel": "regel", "tonart": V.get('tonart', 'heroisch'), "bpm": V.get('bpm', 96), "drop_stil": True, "laut_db": -15, "stumm_bass": 2.0, "szenen": sz},
          open(A+'/skript.json', 'w'), ensure_ascii=False)
subprocess.run(f"python3 /home/user/WebWerk-Design/film/quelle/motiv_serie/baue.py {A}/skript.json {A}/bild >/dev/null", shell=True, check=True)
pink = {p.lower() for p in V['pink']}
W = [{'t': w['t'], 'w': w['w'], 'p': w['w'].lower().strip(',.?:!„“') in pink} for w in worte]
h = open(A+'/bild/seite.html', encoding='utf-8').read()
over = '''<div id="kap" style="position:absolute;left:60px;right:60px;top:1470px;text-align:center;font:900 86px 'Inter Display',Inter,Arial;text-transform:uppercase;color:#fff;text-shadow:0 4px 18px #000;z-index:9"></div>
<div id="tag" style="position:absolute;right:50px;top:110px;background:__AKZ__;color:__TAGF__;font:900 34px Inter,Arial;padding:10px 20px;border-radius:14px;z-index:9">__TAG__</div>
<div id="cta" style="position:absolute;left:90px;right:90px;top:1640px;text-align:center;background:#fff;color:#000;font:900 40px Inter,Arial;padding:20px;border-radius:22px;z-index:9;opacity:0">__CTA__</div>
<script>(function(){const W=__W__, D=__D__, alt=window.render, cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), st=document.getElementById('stage');
['kap','tag','cta'].forEach(i=>st.appendChild(document.getElementById(i))); document.getElementById('ut').style.display='none';
window.render=function(t){ alt(t); let k=-1; for(let i=0;i<W.length;i++) if(t>=W[i].t-0.02) k=i; const c=document.getElementById('kap');
 document.getElementById('cta').style.opacity=cl((t-(D-2.6))/0.3);
 if(k<0||t>W[W.length-1].t+1.2){c.innerHTML='';return;} const w=W[k], pop=cl((t-w.t)/0.09);
 c.innerHTML='<span style="'+(w.p?'color:__AKZ__;font-style:italic':'')+'">'+w.w.replace(/[,.?:!„“]/g,'')+'</span>'; c.style.transform='scale('+(0.82+0.18*pop).toFixed(3)+')'; const L=w.w.replace(/[,.?:!„“]/g,'').length; c.style.fontSize=Math.min(86,Math.floor(960/(L*0.7)))+'px'; };
window.render(0);})();</script>'''.replace('__W__', json.dumps(W, ensure_ascii=False)).replace('__TAG__', V.get('tag', '')).replace('__CTA__', V.get('cta','Folg mir für täglich neue Psycho-Fakten')).replace('__AKZ__', V.get('akzent','#ff2d6f')).replace('__TAGF__', V.get('tagfarbe','#fff')).replace('__D__', f'{dauer:.2f}')
open(A+'/bild/seite.html', 'w', encoding='utf-8').write(h.replace('</body>', over+'</body>'))
subprocess.run(f"ffmpeg -v error -y -i {A}/stimme.wav -i {A}/bild/ton.wav -filter_complex \"[0:a]apad[v];[1:a]volume=-15dB[m];[v][m]amix=inputs=2:duration=longest:normalize=0,atrim=0:{dauer:.2f},afade=t=out:st={dauer-0.8:.2f}:d=0.8,loudnorm=I=-14:TP=-1.0\" -ar 48000 -ac 2 {A}/bild/ton.wav.tmp.wav && mv {A}/bild/ton.wav.tmp.wav {A}/bild/ton.wav", shell=True, check=True)
print(f"{len(V['saetze'])} Saetze, {dauer:.1f} s")
