#!/usr/bin/env python3
"""Ein-Wort-Untertitel im Stil viraler TikTok-Dramen.

Erkennt die gesprochenen Wörter (faster-whisper, Wort-Zeitstempel) und blendet
jedes Wort groß in der Bildmitte ein, solange es gesprochen wird.
Unten steht dauerhaft ein kleiner KI-Hinweis (Art. 50 KI-VO).

Aufruf:
  python3 fabrik/wortuntertitel.py eingabe.mp4 ausgabe.mp4 [--korrektur korrektur.json]

korrektur.json (optional): {"falsch": "richtig", ...} – ersetzt falsch erkannte Wörter.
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


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    ein, aus = sys.argv[1], sys.argv[2]
    korrektur = {}
    if "--korrektur" in sys.argv:
        korrektur = json.loads(Path(sys.argv[sys.argv.index("--korrektur") + 1]).read_text())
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
    filter_ = [f"[0:v][1:v]overlay=(W-w)/2:H-h-{int(hoehe * 0.035)}[v0]"]
    for i, (start, ende, text) in enumerate(liste):
        wortbild(text, breite, tmp / f"w{i}.png")
        eingaben += ["-i", str(tmp / f"w{i}.png")]
        filter_.append(f"[v{i}][{i + 2}:v]overlay=(W-w)/2:H*0.62-h/2:"
                       f"enable='between(t,{start:.3f},{ende:.3f})'[v{i + 1}]")
    befehl = ["ffmpeg", "-v", "error", "-y", *eingaben, "-filter_complex", ";".join(filter_),
              "-map", f"[v{len(liste)}]", "-map", "0:a?", "-c:v", "libx264", "-crf", "18",
              "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
              "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-movflags", "+faststart", aus]
    subprocess.run(befehl, check=True)
    print("Fertig:", aus)


if __name__ == "__main__":
    main()
