# -*- coding: utf-8 -*-
"""Kandidaten-Blatt zum Aussuchen und danach Auswahl laden.
python3 kandidaten.py blatt <ziel> <video>            -> <ziel>/<video>/blatt.png (Zeile = Satz, Spalte = Kandidat 0..9)
python3 kandidaten.py waehle <ziel> <video> 0:3 1:0 ... -> laedt Kandidat 3 fuer Satz 0 usw. (=N kopiert Satz N)"""
import json, sys, os, io, time
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bilder_holen as BH
from bildsuche import Q
modus, ZIEL, v = sys.argv[1], sys.argv[2], sys.argv[3]; o = f'{ZIEL}/{v}'; os.makedirs(o, exist_ok=True)
KJ = f'{o}/kandidaten.json'

def thumb(c):
    if c['quelle'] == 'NASA': return f"https://images-assets.nasa.gov/image/{c['nid']}/{c['nid']}~thumb.jpg"
    if c['quelle'] == 'Pexels': return c['url'].split('?')[0] + '?auto=compress&h=350'
    return c['url'].replace('_b.jpg', '_n.jpg')

if modus == 'blatt':
    kand = json.load(open(KJ)) if os.path.exists(KJ) else {}
    for k, q in enumerate(Q[v]):
        if q.startswith('=') or str(k) in kand: continue
        try: kand[str(k)] = BH.suche(q)[:10]
        except Exception as e: kand[str(k)] = []; print('Suche fehlgeschlagen', q, e)
        json.dump(kand, open(KJ, 'w'), ensure_ascii=False, indent=1); time.sleep(1)
    rows = [k for k in range(len(Q[v])) if not Q[v][k].startswith('=')]
    W = 130; Hh = 200; c = Image.new('RGB', (10 * W + 170, len(rows) * (Hh + 6)), 'white'); d = ImageDraw.Draw(c)
    for r, k in enumerate(rows):
        d.text((4, r * (Hh + 6) + 4), f'{k}: {Q[v][k][:22]}', fill='black')
        for i, cand in enumerate(kand.get(str(k), [])[:10]):
            try:
                im = Image.open(io.BytesIO(BH.hole(thumb(cand)))).convert('RGB'); im.thumbnail((W - 4, Hh - 4))
                c.paste(im, (170 + i * W, r * (Hh + 6))); d.text((172 + i * W, r * (Hh + 6) + 2), str(i), fill='yellow', stroke_width=2, stroke_fill='black')
            except Exception as e: d.text((172 + i * W, r * (Hh + 6) + 60), 'x', fill='red')
    c.save(f'{o}/blatt.png'); print(f'{o}/blatt.png')
else:
    kand = json.load(open(KJ)); qj = f'{o}/quellen.json'; quellen = json.load(open(qj)) if os.path.exists(qj) else {}
    for a in sys.argv[4:]:
        k, i = a.split(':')
        if i.startswith('='): Image.open(f'{o}/{i[1:]}.jpg').save(f'{o}/{k}.jpg', quality=86); quellen[k] = dict(quellen.get(i[1:], {}), wiederholt=True); continue
        c = kand[i.split('.')[0]][int(i.split('.')[1])] if '.' in i else kand[k][int(i)]; BH.zuschnitt(BH.hole(BH.bild_url(c)), f'{o}/{k}.jpg'); quellen[k] = dict(c, suche=Q[v][int(k)])
    for k, q in enumerate(Q[v]):
        if q.startswith('=') and os.path.exists(f'{o}/{q[1:]}.jpg'): Image.open(f'{o}/{q[1:]}.jpg').save(f'{o}/{k}.jpg', quality=86); quellen[str(k)] = dict(quellen.get(q[1:], {}), wiederholt=True)
    json.dump(quellen, open(qj, 'w'), ensure_ascii=False, indent=1); print('ok', v)
