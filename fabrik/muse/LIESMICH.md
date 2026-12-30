# Muse-Runde 1 (vorbereitet 19.12.2026)

`runde1.json`: 14 fertige Prompts (22.–28.12.), je 10 s, 9:16, `muse_video_2_0`.
Ersetzen die Bilder-Videos v15–v31 in der Posting-Zentrale.

Ablauf sobald Plus aktiv ist ("Gekauft"):
1. `balance` pruefen, ob die 7 Gratis-Tage Muse Video 2 aktiv sind.
2. Referenzbild n4.png (970, 67, Peppo) als image_reference nutzen.
3. Je Video: erzeugen, auf 1080x1920 hochskalieren, `wortuntertitel.py`, pruefen.
4. Komprimieren, in die Zentrale laden, Slot (Datum/Zeit aus runde1.json) mit
   neuem Video + gleichem Titel aktualisieren.
In den Gratis-Tagen moeglichst viele Videos auf Vorrat erzeugen (Tageslimit beachten).

Vor dem ersten Video (aus dem Merkzettel):
0. Charakterbogen 970/67/Peppo im Serienstil erzeugen (Bildmodell, ~2 Credits/Bild),
   bestes Bild als feste Referenz speichern. Danach immer dieses Bild verwenden.
Nach jedem Video: Pruef-Durchgang (Kontaktbogen ansehen, Whisper, Text) – erst dann in die Zentrale.

## Dicht schneiden und prüfen (ab 30.12.2026)

1. Rohszenen laden (Job-Nummern stehen in `runde*.json` oder als `_jobs` im Schnittplan) und als `k75-1.mp4`, `k75-2.mp4` … ablegen.
2. Satzanfänge messen: `python3 fabrik/muse/messen.py anfang <szene> <von> <bis>`
3. Schnittplan in `fabrik/muse/dicht/` schreiben und bauen: `python3 fabrik/muse/straffen.py <plan> <roh-ordner> <ausgabe>`
4. Prüfen: `messen.py dicht` (Text, Lautheit), `messen.py tempo` (Stille), `messen.py bild` (TikTok-Oberfläche darüber)

Warum: GELERNT 50.
