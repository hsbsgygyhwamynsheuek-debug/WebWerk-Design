# -*- coding: utf-8 -*-
"""Agent 1 – Ideen: holt die Tageszahlen und Wirtschafts-Schlagzeilen, schreibt fabrik/heute/daten.json.
Zahlen: Yahoo Finance (inoffizielle Schnittstelle), CoinGecko. Schlagzeilen: tagesschau.de (nur als Themenquelle, nie abschreiben)."""
import json, os, urllib.request, urllib.parse, datetime
UA = {'User-Agent': 'Mozilla/5.0'}
def hole(u): return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=20).read())
WERTE = {'^GDAXI': 'DAX', '^GSPC': 'S&P 500', '^IXIC': 'Nasdaq', 'GC=F': 'Gold', 'EURUSD=X': 'Euro/Dollar',
         'SAP.DE': 'SAP', 'SIE.DE': 'Siemens', 'RHM.DE': 'Rheinmetall', 'ALV.DE': 'Allianz', 'VOW3.DE': 'Volkswagen', 'DTE.DE': 'Telekom',
         'NVDA': 'Nvidia', 'AAPL': 'Apple', 'MSFT': 'Microsoft', 'TSLA': 'Tesla', 'AMZN': 'Amazon', 'META': 'Meta', 'GOOGL': 'Alphabet', 'BTC-EUR': 'Bitcoin'}
kurse = []
for s, n in WERTE.items():
    try:
        m = hole(f'https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(s)}?range=1mo&interval=1d')['chart']['result'][0]
        c = [x for x in m['indicators']['quote'][0]['close'] if x is not None]
        kurse.append(dict(symbol=s, name=n, kurs=round(c[-1], 2), vortag=round(c[-2], 2), prozent=round((c[-1] / c[-2] - 1) * 100, 2),
                          verlauf=[round(x, 2) for x in c[-22:]], waehrung=m['meta'].get('currency', '')))
    except Exception as e: print('fehlt', s, e)
try: schlag = [dict(titel=n['title'], datum=n.get('date', '')) for n in hole('https://www.tagesschau.de/api2u/news/?ressort=wirtschaft')['news'][:12]]
except Exception: schlag = []
aktien = [k for k in kurse if k['symbol'] not in ('^GDAXI', '^GSPC', '^IXIC', 'GC=F', 'EURUSD=X')]
top = sorted(aktien, key=lambda k: -abs(k['prozent']))
os.makedirs(os.path.join(os.path.dirname(__file__), 'heute'), exist_ok=True)
d = dict(datum=datetime.date.today().isoformat(), kurse=kurse, groesste_bewegung=top[:3], schlagzeilen=schlag,
         krass=bool(top and abs(top[0]['prozent']) >= 5), stand=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=1))).strftime('%H:%M Uhr'))   # ab 5 % gilt es als "krass" -> News-Video, sonst Erklaervideo
json.dump(d, open(os.path.join(os.path.dirname(__file__), 'heute', 'daten.json'), 'w'), ensure_ascii=False, indent=1)
print(json.dumps(dict(top=[(k['name'], k['prozent']) for k in top[:5]], krass=d['krass'], schlagzeilen=[s['titel'] for s in schlag[:6]]), ensure_ascii=False, indent=1))
