#!/usr/bin/env python3
"""Schneidet eine Geschichte dicht: Pausen raus, Schleife am Ende, große Wörter in der Bildmitte.

Warum: Gemessen am 30.12.2026 wird in den vier viralen Vorbildern in 0 bis 33 % der Zeit nicht
gesprochen, in unseren Geschichten waren es 46 bis 61 % (GELERNT 50). Prüfen mit messen.py.

Aufruf:  python3 fabrik/muse/straffen.py fabrik/muse/dicht/k75.json <roh-ordner> <ausgabe.mp4>

Bauplan (JSON):
  hook     gelbe Zeile in den ersten 2 Sekunden ("|" erzwingt den Zeilenumbruch, auch bei der Frage)
  frage    gelbe Frage über den letzten 1,8 Sekunden (keine eigene Tafel, kein Nachlauf)
  stuecke  Liste aus {"d": "k75-1", "von": 1.4, "bis": 4.2, "zoom": 1.0, "x": 0.5, "y": 0.4,
                      "marke": "3 Monate später", "worthoehe": 0.66, "db": 0, "ton": 1.4,
                      "worte": [[1.71, 2.3, "Der"], ...]}
           Zeiten gelten in der ROHSZENE. zoom > 1 geht näher ans Gesicht (x, y = Mittelpunkt 0..1).
           db macht ein zu leise gesprochenes Stück lauter (z. B. 6). gamma über 1 hellt ein dunkles Stück auf.
           ton holt den Ton von einer anderen Stelle derselben Rohszene als das Bild (sonst weglassen). Die Zeiten
           der Wörter gelten dann im Ton. So landet ein Satz, der zu früh gesprochen wird, auf dem richtigen Gesicht.
           Wörter stehen fest im Bauplan, darum kann hier keine Spracherkennung mehr danebenliegen.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from wortuntertitel import SCHRIFT, textbild  # noqa: E402

B, H, FPS = 1080, 1920, 24
GELB = "#FFD21F"
UEBER = 0.05  # Tonübergang zwischen zwei Stücken in Sekunden


def zeilen(text):
    """Teilt einen Text in höchstens zwei etwa gleich lange Zeilen. "|" gibt den Umbruch vor."""
    if "|" in text:
        return [z.strip() for z in text.upper().split("|")]
    w = text.upper().split()
    if len(" ".join(w)) <= 14:
        return [" ".join(w)]
    m = min(range(1, len(w)), key=lambda i: abs(len(" ".join(w[:i])) - len(" ".join(w[i:]))))
    return [" ".join(w[:m]), " ".join(w[m:])]


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    plan, roh, aus = json.loads(Path(sys.argv[1]).read_text()), Path(sys.argv[2]), sys.argv[3]
    tmp = Path(tempfile.mkdtemp())
    stuecke = plan["stuecke"]

    # 1) Jede Rohszene einmal als Ganzes auf gleiche Lautstärke bringen (sonst pumpt der Ton)
    toene = {}
    laeufe = []
    for d in dict.fromkeys(s["d"] for s in stuecke):
        toene[d] = tmp / f"{d}.wav"
        laeufe.append(subprocess.Popen(
            ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(roh / f"{d}.mp4"),
             "-af", "loudnorm=I=-16:TP=-2:LRA=11", "-ar", "48000", "-ac", "2", str(toene[d])]))
    if any(p.wait() for p in laeufe):
        sys.exit("Ton konnte nicht gelesen werden")

    # 2) Stücke auf ganze Bilder runden, damit Bild und Ton nicht auseinanderlaufen
    ein, filt, vk, t = [], [], "", 0.0
    worte, marken = [], []
    for i, s in enumerate(stuecke):
        von, n = round(s["von"] * FPS) / FPS, round((s["bis"] - s["von"]) * FPS)
        dauer = n / FPS
        z = s.get("zoom", 1.0)
        ein += ["-ss", f"{von:.4f}", "-t", f"{dauer + 0.2:.4f}", "-i", str(roh / f"{s['d']}.mp4")]
        zuschnitt = ""
        if z > 1:
            zuschnitt = (f"crop=iw/{z}:ih/{z}:(iw-iw/{z})*{s.get('x', 0.5)}:(ih-ih/{z})*{s.get('y', 0.35)},")
        if s.get("gamma"):
            zuschnitt += f"eq=gamma={s['gamma']},"
        filt.append(f"[{i}:v]fps={FPS},trim=end_frame={n},setpts=PTS-STARTPTS,{zuschnitt}"
                    f"scale={B}:{H}:flags=lanczos,setsar=1[v{i}]")
        vk += f"[v{i}]"
        ton = s.get("ton", von)
        for a, b, w in s.get("worte", []):
            worte.append([max(t, t + a - ton), min(t + dauer, t + b - ton), w, i, s.get("worthoehe", plan.get("worthoehe", 0.66))])
        if s.get("marke"):
            marken.append((s["marke"], t, t + min(dauer, s.get("marke_s", 1.5))))
        s["_t"], s["_n"], s["_ton"], s["_dauer"] = t, n, ton, dauer
        t += dauer
    gesamt = t

    # 3) Ton: jedes Stück mit kurzem Überhang holen und überblenden (kein Knacken am Schnitt)
    k = len(stuecke)
    for i, s in enumerate(stuecke):
        ein += ["-ss", f"{max(0, s['_ton']):.4f}", "-t", f"{s['_dauer'] + (UEBER if i < k - 1 else 0):.4f}",
                "-i", str(toene[s["d"]])]
        filt.append(f"[{k + i}:a]volume={s.get('db', 0)}dB,aresample=48000,asetpts=PTS-STARTPTS[a{i}]")
    letzter = "a0"
    for i in range(1, k):
        filt.append(f"[{letzter}][a{i}]acrossfade=d={UEBER}:c1=tri:c2=tri[ax{i}]")
        letzter = f"ax{i}"
    filt.append(f"[{letzter}]atrim=0:{gesamt:.4f},afade=t=in:d=0.02,"
                f"afade=t=out:st={gesamt - 0.05:.4f}:d=0.05,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
    filt.append(f"{vk}concat=n={k}:v=1:a=0,eq=contrast=1.06:saturation=1.12,unsharp=5:5:0.6:5:5:0.0[x0]")

    # 4) Texte: Hook oben, Zeitsprung, Frage zum Schluss, ein Wort groß unter der Bildmitte
    bilder = []

    def rein(name, text, anteil, farbe, y, a, b):
        p = tmp / f"{name}.png"
        # Umlautpunkte zählen nicht zur Zeilenhöhe, sonst rutscht „ÄRGERE“ in die Zeile darunter
        punkte = textbild(text, B, p, SCHRIFT, anteil, 0.90, farbe)
        bilder.append((p, y - punkte, a, b))

    for j, z in enumerate(zeilen(plan["hook"])):
        rein(f"hook{j}", z, 0.10, GELB, int(H * (0.102 + j * 0.056)), 0, 2.0)
    for j, (m, a, b) in enumerate(marken):
        rein(f"marke{j}", m.upper(), 0.10, "white", int(H * 0.12), a, b)
    if plan.get("frage"):
        for j, z in enumerate(zeilen(plan["frage"])):
            rein(f"frage{j}", z, 0.09, GELB, int(H * (0.104 + j * 0.053)), gesamt - 1.8, gesamt + 1)
    # Lücken unter 0,25 s schließen, damit nichts flackert – aber nie über einen Schnitt hinweg,
    # sonst steht das Wort auf dem Gesicht der nächsten Person
    for a, b in zip(worte, worte[1:]):
        if a[3] == b[3] and 0 < b[0] - a[1] < 0.25:
            a[1] = b[0]
    for j, (a, b, w, _, hoehe) in enumerate(worte):
        anfang = j == 0 or worte[j - 1][2].endswith((".", "!", "?", "…"))
        wichtig = (w[:1].isupper() and not anfang) or w[:1].isdigit() or w.endswith(("!", "?"))
        p = tmp / f"w{j}.png"
        textbild(w.upper(), B, p, SCHRIFT, 0.10, 0.74, GELB if wichtig else "white")  # rechts liegen die TikTok-Knöpfe
        bilder.append((p, f"H*{hoehe}-h/2", a, b))

    basis = 2 * k
    for j, (p, y, a, b) in enumerate(bilder):
        ein += ["-i", str(p)]
        filt.append(f"[x{j}][{basis + j}:v]overlay=(W-w)/2:{y}:enable='between(t,{a:.3f},{b:.3f})'[x{j + 1}]")

    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *ein, "-filter_complex", ";".join(filt),
                    "-map", f"[x{len(bilder)}]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium",
                    "-crf", "21", "-maxrate", "4.5M", "-bufsize", "9M", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", f"{gesamt:.4f}", aus], check=True)
    redezeit = sum(w[1] - w[0] for w in worte)
    pausen = [worte[0][0]] + [worte[i + 1][0] - worte[i][1] for i in range(len(worte) - 1)] + [gesamt - worte[-1][1]]
    print(f"{plan['name']}: {gesamt:.1f} s | {len(worte)} Wörter = {len(worte) / gesamt * 60:.0f}/min | "
          f"erstes Wort {worte[0][0]:.2f} s | längste Pause {max(pausen):.1f} s | "
          f"ohne Sprache {100 * (gesamt - redezeit) / gesamt:.0f} % | {k} Bilder = alle {gesamt / k:.1f} s")
    print("Text:", " ".join(w[2] for w in worte))


if __name__ == "__main__":
    main()
