#!/usr/bin/env python3
"""Ein-Wort-Untertitel im Stil viraler TikTok-Dramen.

Erkennt die gesprochenen Wörter (faster-whisper, Wort-Zeitstempel) und blendet
jedes Wort groß in der Bildmitte ein, solange es gesprochen wird.
Unten steht dauerhaft ein kleiner KI-Hinweis (Art. 50 KI-VO).

Aufruf:
  python3 fabrik/wortuntertitel.py eingabe.mp4 ausgabe.mp4 [--korrektur korrektur.json]

korrektur.json (optional): {"falsch": "richtig", ...} – ersetzt falsch erkannte Wörter.
--titel "TEIL 1"  --zeile "Er hatte kein Geld …"  blendet oben dauerhaft einen Titel ein
(gelbes Schild + weiße Zeile), wie bei den viralen Serien.
--ende "TEIL 2 FOLGT"  zeigt in den letzten 2,5 Sekunden einen großen Hinweis.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

SCHRIFT = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
HINWEIS = "KI-generiert · fiktive Geschichte"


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


def wortbild(text: str, breite: int, pfad: Path):
    """Ein Wort: weiß, dicker schwarzer Rand, Großbuchstaben, an die Breite angepasst."""
    text = text.upper()
    groesse = int(breite * 0.085)
    schrift = ImageFont.truetype(SCHRIFT, groesse)
    while schrift.getlength(text) > breite * 0.86 and groesse > 20:
        groesse -= 2
        schrift = ImageFont.truetype(SCHRIFT, groesse)
    rand = max(4, groesse // 9)
    box = schrift.getbbox(text, stroke_width=rand)
    w, h = box[2] - box[0] + 8, box[3] - box[1] + 8
    bild = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(bild).text((4 - box[0], 4 - box[1]), text, font=schrift, fill="white",
                              stroke_width=rand, stroke_fill="black")
    bild.save(pfad)


def hinweisbild(breite: int, pfad: Path):
    schrift = ImageFont.truetype(SCHRIFT, int(breite * 0.026))
    box = schrift.getbbox(HINWEIS, stroke_width=2)
    bild = Image.new("RGBA", (box[2] - box[0] + 6, box[3] - box[1] + 6), (0, 0, 0, 0))
    ImageDraw.Draw(bild).text((3 - box[0], 3 - box[1]), HINWEIS, font=schrift,
                              fill=(255, 255, 255, 210), stroke_width=2, stroke_fill=(0, 0, 0, 160))
    bild.save(pfad)


def schild(text: str, breite: int, pfad: Path, gelb=True, anteil=0.055):
    """Titel-Schild: gelber Kasten mit schwarzer Schrift, oder weiße Schrift mit Rand."""
    groesse = int(breite * anteil)
    schrift = ImageFont.truetype(SCHRIFT, groesse)
    while schrift.getlength(text) > breite * 0.88 and groesse > 16:
        groesse -= 2
        schrift = ImageFont.truetype(SCHRIFT, groesse)
    rand = 0 if gelb else max(3, groesse // 10)
    box = schrift.getbbox(text, stroke_width=rand)
    pad = int(groesse * 0.35) if gelb else 4
    w, h = box[2] - box[0] + 2 * pad, box[3] - box[1] + 2 * pad
    bild = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(bild)
    if gelb:
        d.rounded_rectangle((0, 0, w - 1, h - 1), radius=int(groesse * 0.25), fill=(255, 214, 10, 255))
        d.text((pad - box[0], pad - box[1]), text, font=schrift, fill="black")
    else:
        d.text((pad - box[0], pad - box[1]), text, font=schrift, fill="white",
               stroke_width=rand, stroke_fill="black")
    bild.save(pfad)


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

    liste = woerter(ein)
    for eintrag in liste:
        eintrag[2] = korrektur.get(eintrag[2], eintrag[2])
    print("Erkannt:", " ".join(t for _, _, t in liste))

    tmp = Path(tempfile.mkdtemp())
    hinweisbild(breite, tmp / "hinweis.png")
    eingaben = ["-i", ein, "-i", str(tmp / "hinweis.png")]
    filter_ = [f"[0:v][1:v]overlay=(W-w)/2:H-h-{int(hoehe * 0.035)}[h0]"]
    letzte, n = "h0", 2
    dauer = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                  "-of", "csv=p=0", ein], capture_output=True, text=True).stdout)
    extras = []  # (bild, y-ausdruck, enable)
    if option("--titel"):
        schild(option("--titel").upper(), breite, tmp / "titel.png", gelb=True, anteil=0.065)
        extras.append(("titel.png", f"{int(hoehe * 0.11)}", None))
    if option("--zeile"):
        schild(option("--zeile"), breite, tmp / "zeile.png", gelb=False, anteil=0.045)
        extras.append(("zeile.png", f"{int(hoehe * 0.17)}", None))
    if option("--ende"):
        schild(option("--ende").upper(), breite, tmp / "ende.png", gelb=True, anteil=0.08)
        extras.append(("ende.png", "(H-h)/2-H*0.12", f"gte(t,{max(0, dauer - 2.5):.2f})"))
    for datei, y, en in extras:
        eingaben += ["-i", str(tmp / datei)]
        e = f":enable='{en}'" if en else ""
        filter_.append(f"[{letzte}][{n}:v]overlay=(W-w)/2:{y}{e}[x{n}]")
        letzte, n = f"x{n}", n + 1
    filter_.append(f"[{letzte}]null[v0]")
    for i, (start, ende, text) in enumerate(liste):
        wortbild(text, breite, tmp / f"w{i}.png")
        eingaben += ["-i", str(tmp / f"w{i}.png")]
        filter_.append(f"[v{i}][{i + n}:v]overlay=(W-w)/2:H*0.62-h/2:"
                       f"enable='between(t,{start:.3f},{ende:.3f})'[v{i + 1}]")
    befehl = ["ffmpeg", "-v", "error", "-y", *eingaben, "-filter_complex", ";".join(filter_),
              "-map", f"[v{len(liste)}]", "-map", "0:a?", "-c:v", "libx264", "-crf", "18",
              "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
              "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-movflags", "+faststart", aus]
    subprocess.run(befehl, check=True)
    print("Fertig:", aus)


if __name__ == "__main__":
    main()
