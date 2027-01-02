#!/usr/bin/env python3
"""Ein-Wort-Untertitel im Stil viraler TikTok-Dramen.

Erkennt die gesprochenen Wörter (faster-whisper, Wort-Zeitstempel) und blendet
jedes Wort groß in der Bildmitte ein, solange es gesprochen wird.
Der KI-Hinweis kommt über den TikTok-Schalter „KI-generierte Inhalte“, nicht ins Bild.

Aufruf:
  python3 fabrik/wortuntertitel.py eingabe.mp4 ausgabe.mp4 [--korrektur korrektur.json]

korrektur.json (optional): {"falsch": "richtig", ...} – ersetzt falsch erkannte Wörter;
  "_zusatz": [[4.0, 4.8, "42!"]] ergänzt verschluckte Wörter (z. B. Schreie).
--hook "Wer war das?!"  zeigt die Frage 2,5 s groß in Gelb, danach klein als Titel.
--titel "Teil 1"  blendet oben dezent einen Titel ein (weiß, weicher Schatten).
--zeile "…"  optionale zweite Zeile darunter.
--frage "Und du?"  zeigt die Frage an die Zuschauer groß und gelb in den letzten 2,5 Sekunden.
--ende "Teil 2 folgt"  dunkelt die letzten 2,5 Sekunden ab und zeigt den Text groß in der Mitte.
--ton roh.mp4 --versatz 0.8  Wörter im ungekürzten Original erkennen und um 0,8 s vorziehen
  (gekürzter Ton führt sonst zu Erkennungsfehlern).
--marke "TAG 1@2.5-4"  (mehrfach) zeigt einen großen weißen Zwischentitel im angegebenen Zeitraum.
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SCHRIFT = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
SCHRIFT_TITEL = "/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf"


def woerter(video: str):
    """Liefert [(start, ende, wort), ...] aus der Tonspur."""
    pcm = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", video, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
        capture_output=True, check=True).stdout
    audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    from faster_whisper import WhisperModel
    modell = WhisperModel("small", compute_type="int8")
    segmente, _ = modell.transcribe(audio, language="de", word_timestamps=True, vad_filter=True)
    liste = []
    for s in segmente:
        for w in s.words or []:
            t = w.word.strip()
            if t:
                liste.append([w.start, w.end, t])
    # Lücken zwischen Wörtern eines Satzes schließen, damit nichts flackert
    for a, b in zip(liste, liste[1:]):
        if 0 < b[0] - a[1] < 0.25:
            a[1] = b[0]
    return liste


def textbild(text: str, breite: int, pfad: Path, schriftdatei: str, anteil: float, max_anteil=0.86, farbe="white"):
    """Weiße Schrift mit feinem Rand und weichem Schatten – ruhig, filmisch, gut lesbar.

    Gibt zurück, wie viele Pixel Umlautpunkte über die Großbuchstaben hinausragen (ohne Umlaut 0).
    """
    groesse = int(breite * anteil)
    schrift = ImageFont.truetype(schriftdatei, groesse)
    while schrift.getlength(text) > breite * max_anteil and groesse > 16:
        groesse -= 2
        schrift = ImageFont.truetype(schriftdatei, groesse)
    rand = max(2, groesse // 16)
    weich = max(4, groesse // 6)
    box = schrift.getbbox(text, stroke_width=rand)
    pad = weich * 2
    w, h = box[2] - box[0] + 2 * pad, box[3] - box[1] + 2 * pad
    ox, oy = pad - box[0], pad - box[1]
    schatten = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(schatten).text((ox, oy + groesse // 18), text, font=schrift, fill=(0, 0, 0, 200),
                                  stroke_width=rand * 2, stroke_fill=(0, 0, 0, 200))
    schatten = schatten.filter(ImageFilter.GaussianBlur(weich))
    ImageDraw.Draw(schatten).text((ox, oy), text, font=schrift, fill=farbe,
                                  stroke_width=rand, stroke_fill=(0, 0, 0, 230))
    schatten.save(pfad)
    return max(0, schrift.getbbox("H", stroke_width=rand)[1] - box[1])


def option(name):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else None


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    ein, aus = sys.argv[1], sys.argv[2]
    korrektur = json.loads(Path(option("--korrektur")).read_text()) if option("--korrektur") else {}
    breite, hoehe = map(int, subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
         "-of", "csv=p=0", ein], capture_output=True, text=True, check=True).stdout.strip().split(","))

    breite, hoehe = 1080, 1920  # TikTok-Standard; 720p wirkt auf dem Handy weich
    # "_zusatz": [[start, ende, "Wort"], ...] ergänzt Wörter, die die Erkennung verschluckt (z. B. Schreie)
    zusatz = korrektur.pop("_zusatz", [])
    liste = woerter(option("--ton") or ein)
    for eintrag in liste:
        # Fremdzeichen aus Erkennungsfehlern entfernen (z. B. chinesische Zeichen)
        wort = "".join(z for z in eintrag[2] if z.isascii() or z in "äöüÄÖÜß„“…–")
        eintrag[2] = korrektur.get(wort, wort)
    # leere Korrektur = Wort weglassen; Summen ("Hm", "Mhm") wird nie als Untertitel gezeigt
    liste = [e for e in liste if e[2] and not re.fullmatch(r"[HhMm]+[.,!?…]*", e[2])]
    liste = sorted(liste + [list(z) for z in zusatz])
    versatz = float(option("--versatz") or 0)
    liste = [[max(0, a - versatz), b - versatz, t] for a, b, t in liste if b - versatz > 0.15]
    print("Erkannt:", " ".join(t for _, _, t in liste))

    tmp = Path(tempfile.mkdtemp())
    dauer = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                  "-of", "csv=p=0", ein], capture_output=True, text=True).stdout)
    ende_ab = max(0, dauer - 2.5)
    eingaben = ["-i", ein]
    # Am Ende leicht abdunkeln, damit der Cliffhanger-Text wirkt
    abdunkeln = (f",drawbox=x=0:y=0:w=iw:h=ih:color=black@0.30:t=fill:enable='gte(t,{ende_ab:.2f})'"
                 if option("--ende") else "")
    # Hochskalieren + etwas mehr Kontrast/Farbe + leicht nachschärfen: wirkt wie bei den viralen Clips
    politur = ("scale=1080:1920:flags=lanczos,eq=contrast=1.06:saturation=1.12,"
               "unsharp=5:5:0.6:5:5:0.0")
    filter_ = [f"[0:v]{politur}{abdunkeln}[h0]"]
    letzte, n = "h0", 1
    extras = []  # (bild, y-ausdruck, enable)
    if option("--titel"):
        textbild(option("--titel"), breite, tmp / "titel.png", SCHRIFT_TITEL, 0.064)
        en = f"lt(t,{ende_ab:.2f})" if option("--ende") else None
        if option("--hook"):
            en = "gte(t,2.5)"
        if option("--frage"):
            en = f"between(t,2.5,{ende_ab:.2f})" if option("--hook") else f"lt(t,{ende_ab:.2f})"
        extras.append(("titel.png", f"{int(hoehe * 0.10)}", en))
    if option("--hook"):
        # Große gelbe Hook-Frage in den ersten 2,5 Sekunden (wie bei den viralen Vorbildern)
        w = option("--hook").upper().split()
        mitte = min(range(1, len(w) + 1), key=lambda i: abs(len(" ".join(w[:i])) - len(" ".join(w[i:]))))
        zeilen = [" ".join(w[:mitte]), " ".join(w[mitte:])] if len(" ".join(w)) > 14 else [" ".join(w)]
        for i, z in enumerate(x for x in zeilen if x):
            textbild(z, breite, tmp / f"hook{i}.png", SCHRIFT, 0.12, 0.90, "#FFD21F")
            extras.append((f"hook{i}.png", f"{int(hoehe * (0.10 + i * 0.075))}", "lt(t,2.5)"))
    if option("--frage"):
        # Frage an die Zuschauer in den letzten 2,5 Sekunden: groß, gelb, oben. Bringt Kommentare.
        w = option("--frage").upper().split()
        mitte = min(range(1, len(w) + 1), key=lambda i: abs(len(" ".join(w[:i])) - len(" ".join(w[i:]))))
        zeilen = [" ".join(w[:mitte]), " ".join(w[mitte:])] if len(" ".join(w)) > 14 else [" ".join(w)]
        for i, z in enumerate(x for x in zeilen if x):
            textbild(z, breite, tmp / f"frage{i}.png", SCHRIFT, 0.11, 0.90, "#FFD21F")
            extras.append((f"frage{i}.png", f"{int(hoehe * (0.10 + i * 0.07))}", f"gte(t,{ende_ab:.2f})"))
    # --marke "TAG 1@2.5-3.96" (mehrfach möglich): großer weißer Zwischentitel für einen Zeitraum,
    # unter dem kleinen Titel – z. B. für „Tag 1 vs. Tag 100“
    for j, m in enumerate(sys.argv[i + 1] for i, a in enumerate(sys.argv) if a == "--marke"):
        text, zeit = m.rsplit("@", 1)
        von, bis = zeit.split("-")
        textbild(text.upper(), breite, tmp / f"marke{j}.png", SCHRIFT, 0.10, 0.90)
        extras.append((f"marke{j}.png", f"{int(hoehe * 0.20)}", f"between(t,{von},{bis})"))
    if option("--zeile"):
        textbild(option("--zeile"), breite, tmp / "zeile.png", SCHRIFT_TITEL, 0.036)
        extras.append(("zeile.png", f"{int(hoehe * 0.145)}", f"lt(t,{ende_ab:.2f})" if option("--ende") else None))
    if option("--ende"):
        textbild(option("--ende").upper(), breite, tmp / "ende.png", SCHRIFT, 0.085)
        extras.append(("ende.png", "(H-h)/2", f"gte(t,{ende_ab:.2f})"))
    for datei, y, en in extras:
        eingaben += ["-i", str(tmp / datei)]
        e = f":enable='{en}'" if en else ""
        filter_.append(f"[{letzte}][{n}:v]overlay=(W-w)/2:{y}{e}[x{n}]")
        letzte, n = f"x{n}", n + 1
    filter_.append(f"[{letzte}]null[v0]")
    for i, (start, ende, text) in enumerate(liste):
        # Schlüsselwörter gelb (wie bei den viralen Vorbildern): Nomen mitten im Satz, Zahlen, Ausrufe/Fragen
        satzanfang = i == 0 or liste[i - 1][2].endswith((".", "!", "?"))
        wichtig = (text[:1].isupper() and not satzanfang) or text[:1].isdigit() or text.endswith(("!", "?"))
        textbild(text.upper(), breite, tmp / f"w{i}.png", SCHRIFT, 0.066, farbe="#FFD21F" if wichtig else "white")
        eingaben += ["-i", str(tmp / f"w{i}.png")]
        filter_.append(f"[v{i}][{i + n}:v]overlay=(W-w)/2:H*0.74-h/2:"
                       f"enable='between(t,{start:.3f},{min(ende, ende_ab if option('--ende') else ende):.3f})'[v{i + 1}]")
    befehl = ["ffmpeg", "-v", "error", "-y", *eingaben, "-filter_complex", ";".join(filter_),
              "-map", f"[v{len(liste)}]", "-map", "0:a?", "-c:v", "libx264", "-crf", "15",
              "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
              "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-movflags", "+faststart", aus]
    subprocess.run(befehl, check=True)
    print("Fertig:", aus)


if __name__ == "__main__":
    main()
