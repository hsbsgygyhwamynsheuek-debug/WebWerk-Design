---
name: roblox-viral
description: Checkliste für jedes Feature eines Roblox-Spiels – sofort verständlich, weniger Absprünge, Grund zum Wiederkommen, Spaß mit Freunden, sichtbar im Kurzvideo, fair und regelkonform. Verwenden, bevor ein Roblox-Feature geplant, gebaut oder abgenommen wird.
---

# Roblox-Feature-Check

Vor dem Bauen beantworten, nach dem Bauen noch einmal. Jede Antwort braucht
einen Beleg: Bild, Messwert, Test oder Quelle. „Bestimmt" ist kein Beleg.

## Die sechs Fragen

| # | Frage | Bestanden, wenn |
| --- | --- | --- |
| 1 | In 10 Sekunden verständlich? | Jemand, der das Spiel nicht kennt, macht das Richtige, ohne einen Satz zu lesen. |
| 2 | Weniger Absprünge in den ersten 3 Minuten? | Es nimmt eine Wartezeit, eine Frage oder ein Fenster weg oder bringt einen Erfolg nach vorn. |
| 3 | Grund, morgen wiederzukommen? | Man kann den Grund in einem Satz sagen, und der Spieler sieht ihn, bevor er geht. |
| 4 | Spaß mit Freunden? | Zu zweit passiert etwas, das allein nicht passiert. |
| 5 | Sieht man es in einem 10-Sekunden-Video? | Es ist ohne Ton und ohne Erklärung auf einem Handy erkennbar. |
| 6 | Fair und regelkonform? | Alle Punkte unten sind erfüllt. |

**Entscheidung:** Frage 6 ist Pflicht. Von 1 bis 5 müssen mindestens zwei klar
mit Ja beantwortet sein, und keine darf schlechter werden als vorher. Sonst
weglassen oder kleiner bauen.

## Zu Frage 6: fair und regelkonform

- **Kein bezahlter Zufall, auch nicht über Umwege.** Den ganzen Weg verfolgen:
  Robux → Spielgeld → Gegenstand → Zufall. Endet eine Kette von Käufen in einem
  Zufallsergebnis, zählt die ganze Kette, auch wenn der letzte Schritt gratis
  heißt. Regel: https://create.roblox.com/docs/production/monetization/paid-random-items
- Sauberster Weg: Käufe enden immer in etwas Festem, das man vorher sieht.
  Zufall gibt es nur durch Spielen.
- Der Server rechnet und prüft alles. Der Client bittet nur.
- Spielstände: neue Felder ergänzen, alte nie umdeuten. Eine Änderung am
  Format bekommt eine Versionsnummer und einen Test mit einem alten Stand.
- Test- und Event-Befehle nur für den Besitzer, auf dem Server geprüft.
- Countdowns sind echt. Kein Zähler, der von vorn beginnt.
- Roboter sind als Roboter erkennbar.
- Keine fremden Figuren, Bilder, Namen oder Musik ohne Lizenz. Keine Links
  oder Hinweise auf fremde Plattformen im Spiel.

## Ablauf

1. Feature in einem Satz beschreiben, die sechs Fragen beantworten.
2. Werte in `Config`, Handy zuerst.
3. Bauen, genau ein Feature.
4. Testen: allein, zu zweit, mit altem Spielstand, mit schlechtem Netz.
5. Die sechs Fragen noch einmal, diesmal mit Beleg.
6. Aufschreiben, was **nicht** getestet werden konnte.

## Vorlage

```
Feature:
Satz:
1 Verständlich:   ja/nein – Beleg
2 Absprünge:      ja/nein – Beleg
3 Morgen:         ja/nein – Beleg
4 Freunde:        ja/nein – Beleg
5 Video:          ja/nein – Beleg
6 Fair:           ja/nein – Weg des Geldes:
Nicht getestet:
```
