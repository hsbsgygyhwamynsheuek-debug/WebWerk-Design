# -*- coding: utf-8 -*-
"""Holt je Satz ein passendes Foto (Liste in bildsuche.py) und schneidet es auf 1080x1920 zu.
Quellen: NASA (gemeinfrei), Pexels (Pexels-Lizenz, wenn der Schlüssel greift), sonst Openverse nur CC0/gemeinfrei.
python3 bilder_holen.py <zielordner> [video ...]   -> <ziel>/<video>/<k>.jpg + quellen.json, kandidaten.json"""
import json, sys, os, time, io, urllib.parse, urllib.request
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from bildsuche import Q
UA = {'User-Agent': 'WebWerkBildsuche/1.0 (Schulprojekt)'}

def hole(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r: return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 429:
                b = e.read().decode('utf-8', 'ignore'); w = 30
                try: w = min(400, int(''.join(c for c in json.loads(b)['detail'] if c.isdigit()) or 30) + 2)
                except Exception: pass
                print('  warte', w, 's', flush=True); time.sleep(w); continue
            raise
    raise RuntimeError('zu oft gedrosselt: ' + url)

PEXELS = None
def pexels_ok():
    global PEXELS
    if PEXELS is None:
        try: hole('https://api.pexels.com/v1/search?query=bee&per_page=1', 1); PEXELS = True
        except Exception: PEXELS = False
    return PEXELS

def suche(q):
    if q.startswith('nasa:'):
        d = json.loads(hole('https://images-api.nasa.gov/search?media_type=image&q=' + urllib.parse.quote(q[5:])))
        out = []
        for it in d['collection']['items'][:8]:
            nid = it['data'][0]['nasa_id']; t = it['data'][0].get('title', '')
            out.append(dict(quelle='NASA', lizenz='gemeinfrei (NASA)', titel=t, seite=f'https://images.nasa.gov/details/{nid}', nid=nid))
        return out
    if pexels_ok():
        d = json.loads(hole('https://api.pexels.com/v1/search?orientation=portrait&per_page=8&query=' + urllib.parse.quote(q)))
        return [dict(quelle='Pexels', lizenz='Pexels-Lizenz', titel=p.get('alt', ''), seite=p['url'], url=p['src']['large2x'], autor=p['photographer']) for p in d['photos']]
    d = json.loads(hole('https://api.openverse.org/v1/images/?license=cc0,pdm&mature=false&page_size=12&q=' + urllib.parse.quote(q)))
    out = []
    for r in d['results']:
        if 'staticflickr' not in r['url']: continue            # Wikimedia blockt hier Downloads
        if r.get('width') and r.get('height') and r['width'] / r['height'] > 2.0: continue
        out.append(dict(quelle='Openverse/' + r.get('source', ''), lizenz=r['license'].upper(), titel=r.get('title', ''), seite=r.get('foreign_landing_url', ''), url=r['url'], autor=r.get('creator', '')))
    return out

def bild_url(k):
    if k['quelle'] == 'NASA':
        hs = [i['href'] for i in json.loads(hole(f"https://images-api.nasa.gov/asset/{k['nid']}"))['collection']['items']]
        for s in ('~large.jpg', '~orig.jpg', '~medium.jpg', '~small.jpg'):
            for h in hs:
                if h.endswith(s): return h.replace('http://', 'https://')
    return k['url']

def zuschnitt(raw, ziel):
    im = Image.open(io.BytesIO(raw)).convert('RGB'); w, h = im.size; s = max(1080 / w, 1920 / h)
    im = im.resize((max(1080, round(w * s)), max(1920, round(h * s))), Image.LANCZOS); w, h = im.size
    im.crop(((w - 1080) // 2, (h - 1920) // 2, (w - 1080) // 2 + 1080, (h - 1920) // 2 + 1920)).save(ziel, quality=86)

if __name__ == '__main__':
    ZIEL = sys.argv[1]; NUR = sys.argv[2:] or list(Q)
    for v in NUR:
        o = f'{ZIEL}/{v}'; os.makedirs(o, exist_ok=True); quellen = {}; kand = {}
        for k, q in enumerate(Q[v]):
            if q.startswith('='): continue
            if os.path.exists(f'{o}/{k}.jpg'): continue
            ks = suche(q); kand[k] = ks; ok = False
            for c in ks[:5]:
                try: zuschnitt(hole(bild_url(c)), f'{o}/{k}.jpg'); quellen[k] = dict(c, suche=q); ok = True; break
                except Exception as e: print('  fehlgeschlagen', q, str(e)[:80], flush=True)
            print(v, k, q, '->', quellen.get(k, {}).get('quelle', 'NICHTS'), flush=True)
            time.sleep(1.5)
        for k, q in enumerate(Q[v]):
            if q.startswith('='):
                src = int(q[1:]);
                if os.path.exists(f'{o}/{src}.jpg'): Image.open(f'{o}/{src}.jpg').save(f'{o}/{k}.jpg', quality=86)
        alt = json.load(open(f'{o}/quellen.json')) if os.path.exists(f'{o}/quellen.json') else {}
        alt.update({str(k): x for k, x in quellen.items()}); json.dump(alt, open(f'{o}/quellen.json', 'w'), ensure_ascii=False, indent=1)
        json.dump({str(k): x for k, x in kand.items()}, open(f'{o}/kandidaten.json', 'w'), ensure_ascii=False, indent=1)
    print('FERTIG-ALLE')
