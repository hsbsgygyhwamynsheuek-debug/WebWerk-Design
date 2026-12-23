---
name: sicher
description: Speichern, Käufe und Server-Prüfungen eines Roblox-Spiels testen. Verwenden bei „/sicher“, nach Änderungen an Remotes, Preisen oder Spielständen und vor jedem Hochladen.
---

# Sicher

## Speichern

- [ ] Alter Spielstand ohne neue Felder lädt.
- [ ] Laden schlägt fehl → nicht mit leerem Stand weiterspielen lassen.
- [ ] Gehen, Absturz, Serverende: letzter Stand ist da. Zwei Server gleichzeitig: nichts doppelt.
- [ ] Name des DataStores und alle Kennungen (IDs) unverändert.

## Käufe

- [ ] Preis kommt vom Server, nie vom Gerät. Zu wenig Geld → nichts passiert.
- [ ] Zweimal schnell getippt → einmal bezahlt.
- [ ] Robux-Kauf wird erst nach dem Speichern bestätigt und nie doppelt gutgeschrieben.
- [ ] ID = 0 → es erscheint kein Kauffenster.
- [ ] Kein bezahlter Zufall, auch nicht über gekauftes Spielgeld.

## Server-Prüfungen

Für **jedes** Remote: falscher Typ, `nil`, NaN, riesige Zahl, Tabelle, 100 Aufrufe je Sekunde, zu weit weg, falscher Moment.
Der Server muss still ablehnen. Test-Befehle nur für den Besitzer, auf dem Server geprüft.

## Ergebnis

Tabelle: Prüfung · Test · Ergebnis. Jeder Fehler bekommt zuerst einen Test, der rot ist, dann die Behebung.

## Regeln für alle Schritte

- Erst PLAN.md und `git log` lesen, dann genau **eine** Sache ändern.
- `--!strict`, der Server entscheidet, Werte stehen in `Config`, alte Spielstände bleiben gültig.
- Nichts kaufen, installieren, veröffentlichen oder löschen ohne Okay.
- Keine Tests erfinden. Was nicht lief: `NICHT GETESTET – Grund: …`.
- Zum Schluss: testen, committen, PLAN.md aktualisieren.
