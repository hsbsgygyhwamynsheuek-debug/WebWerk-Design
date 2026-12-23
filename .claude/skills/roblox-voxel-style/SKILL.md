---
name: roblox-voxel-style
description: Voxel- und Blockstil für Roblox-Spiele – kräftige Farben, gestufte Formen, Comic-Schrift, Belohnungs-Animationen. Verwenden bei jeder Roblox-Welt, Figur, Deko oder Animation, die nach Klötzchen aussehen und auch auf dem Handy flüssig laufen soll.
---

# Voxel-Stil für Roblox

Ein Voxel-Spiel sieht nicht gut aus, weil es viele Blöcke hat, sondern weil
jeder Block eine klare Farbe, eine klare Kante und einen Grund hat.

## Erst schauen, dann bauen

1. Drei bis fünf Referenzbilder ansehen. Zu jedem notieren: Hauptfarben, wo ist
   es hell, welche Form wiederholt sich, was bewegt sich.
2. Daraus einen Prompt nach `references/prompt.md` schreiben.
3. **Prinzipien übernehmen, keine fremden Figuren, Logos oder Modelle.**
4. Nach jedem Umbau Bilder aus Spielersicht rendern und neben die Referenz legen.
   Nicht aus dem Gedächtnis urteilen.

## Farbe

- Farben zuerst festlegen, dann modellieren. Je Welt: Boden, Klippe, Laub,
  Akzent, Himmel. Mehr als fünf Grundfarben ergeben Matsch.
- Kräftig statt pastellig: Sättigung über 0,55. Nur Schnee und Wolken sind weiß.
- Boden und Klippe müssen sich in Farbton **und** Helligkeit unterscheiden.
- Jede höhere Lage eines Objekts wird 6–8 % heller. Das zeichnet die Kanten,
  auch ohne Schatten.
- Sammelbares hat eine Farbe, die in der Landschaft nicht vorkommt.
- Tagsüber kaum Dunst (`Atmosphere.Density` um 0,07). Dunst frisst Sättigung,
  und die Ferne wird grau. Nur nachts darf es mehr sein.
- **Gegenfarbe ins Laub:** Violett auf Gras, Türkis auf Sand. Ein Teil der Pflanzen
  reicht, sonst ist die Welt nur grün auf grün.
- **Schachbrett aus einer Farbe:** Der zweite Ton ist derselbe Farbton, nur satter
  (+0,13) und dunkler (× 0,86). Grau dazumischen macht den Boden schmutzig.

## Form

- Nur Quader. Kugeln und Zylinder brechen den Stil und kosten mehr Dreiecke.
- **Rund wirkt es durch ausgesparte Ecken:** zwei Quader über Kreuz ergeben eine
  Scheibe mit Stufen. Mehrere davon gestapelt ergeben Baumkrone, Busch, Ballon.
- **Berge sind Stapel:** 4–6 Lagen, jede schmaler und leicht versetzt.
- **Klippen brauchen drei Dinge:** Wand, Graskante mit Überstand, herabhängende
  Zapfen in verschiedenen Längen. Dazu einzelne vorstehende Steine.
- Drei Größen mischen: ein großes Wahrzeichen, mittlere Bäume, kleine Pilze und
  Blumen. Nur mittlere Teile wirken leer.
- **Blick einrahmen:** Links und rechts vom Start steht etwas Hohes (Felsbogen,
  Mauer), dazwischen liegt das Ziel. Eine offene Wiese wirkt sonst leer.
- **Etwas Großes nah an die Kamera:** Ein Pilz, der höher ist als die Figur, zeigt
  den Maßstab. Lauter Kleinkram in der Ferne tut das nicht.
- Punkte und Verzierungen stehen als kleine Würfel auf den Stufen. Flach an der
  Wand sehen sie aus wie Fenster.
- Große glatte Mauern mit einzelnen vorstehenden Ziegeln aufbrechen.
- Objekte in 90°-Schritten drehen. Beliebige Winkel sehen nach Unfall aus.

## Leistung (Handy zuerst)

- Ein Voxel ist kein Part. Große Flächen sind **ein** Quader, kleine Blöcke
  stehen nur dort, wo man sie sieht (Kanten, Spitzen, Gesichter).
- Richtwert für reine Deko: unter 4000 Parts am PC, unter 2000 am Handy.
- `Anchored`, kein `CanCollide`, `CanQuery`, `CanTouch`; Schatten nur bei Großem.
- Alles `SmoothPlastic` oder `Neon`: gleiche Teile zeichnet Roblox gesammelt.
- Über mehrere Bilder verteilt bauen, viele bewegte Teile mit `BulkMoveTo`.

## Animation

Jede Belohnung hat vier Takte: **Ankündigen → Halten → Knall → Ausklang.**

- Ankündigen (0,2–0,5 s): zittern, zusammenziehen, Licht wird dunkler.
- Knall (ein Bild): Größe 1,4–1,9, Blitz, Farbe wechselt, Kamera ruckt.
- Ausklang (0,3 s): federt auf Größe 1 zurück, Splitter fliegen und hüpfen.
- Seltenes dauert länger als Häufiges. Häufiges bleibt unter 2 s.
- Immer überspringbar, und bei „Bewegung reduzieren“ nur eine Karte zeigen.
- Der Server entscheidet das Ergebnis, die Animation zeigt es nur.

## Schrift

- Rund und fett (`FredokaOne`), weiß oder in der Farbe des Ereignisses.
- Dicke dunkle Umrandung: etwa ein Zwölftel der Schriftgröße.
- Regenbogen nur für den einen größten Moment.

## Vor dem Abgeben

- [ ] Bild aus Spielersicht liegt neben der Referenz und hält mit
- [ ] Kein Pastell, kein grauer Schleier, keine Kugeln in der Landschaft
- [ ] Wege und Sammelbares sind in einer Sekunde zu erkennen
- [ ] Bilder in Handygröße geprüft
- [ ] Teile gezählt, Budget eingehalten
- [ ] Nichts Fremdes nachgebaut
