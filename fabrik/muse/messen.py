#!/usr/bin/env python3
"""Misst und prüft Geschichten (GELERNT 50). Kostet keine Credits.

  messen.py tempo  <video> [sekunden] [sprache]    Wörter je Minute, Stille, Schnitte
  messen.py anfang <video> <von> <bis>             Lautstärke in 50-ms-Schritten: Wo beginnt der Satz wirklich?
  messen.py dicht  <plan.json> <video>             Gesagt wie geplant? Lautheit und Pegel an den Schnitten
  messen.py bild   <aus.jpg> <video> <sek> [sek …] Einzelbilder mit nachgebauter TikTok-Oberfläche
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

SCHRIFT_UI = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def ton(datei, rate=16000, filter_=None, dauer=None):
    """Ton als Mono-Array zwischen -1 und 1."""
    befehl = ["ffmpeg", "-nostdin", "-v", "error", *(["-t", str(dauer)] if dauer else []), "-i", str(datei),
              "-ac", "1", "-ar", str(rate), *(["-af", filter_] if filter_ else []), "-f", "s16le", "-"]
    roh = subprocess.run(befehl, capture_output=True, check=True).stdout
    return np.frombuffer(roh, np.int16).astype(np.float32) / 32768


def pegel(x):
    return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-6) if len(x) else -120.0


def erkenne(x, sprache, vad):
    from faster_whisper import WhisperModel
    modell = WhisperModel("small", compute_type="int8", cpu_threads=2)
    teile, _ = modell.transcribe(x, language=sprache, word_timestamps=True, vad_filter=vad,
                                 condition_on_previous_text=False)
    return [(w.start, w.end, w.word.strip()) for t in teile for w in t.words or []]


def laenge(datei):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                 str(datei)], capture_output=True, text=True, check=True).stdout)


def tempo(datei, bis=None, sprache="de"):
    bis = float(bis) if bis else laenge(datei)
    w = erkenne(ton(datei, dauer=bis), sprache, True)
    if not w:
        sys.exit("Keine Sprache erkannt.")
    log = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-t", str(bis), "-i", datei, "-vf",
                          "select='gt(scene,0.22)',showinfo", "-an", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    c = [float(t) for t in re.findall(r"pts_time:([\d.]+)", log)]
    c = [t for i, t in enumerate(c) if i == 0 or t - c[i - 1] > 0.25]
    luecken = [w[0][0]] + [b[0] - a[1] for a, b in zip(w, w[1:])] + [bis - w[-1][1]]
    still = sum(g for g in luecken if g > 0.7)
    print(f"{Path(datei).name}: {bis:.1f} s | erstes Wort {w[0][0]:.1f} s | {len(w)} Wörter = {len(w) / bis * 60:.0f}/min | "
          f"Stille (Pausen über 0,7 s) {still / bis * 100:.0f} % | längste Pause {max(luecken):.1f} s | "
          f"{len(c)} Schnitte = alle {bis / (len(c) + 1):.1f} s")


def anfang(datei, von, bis):
    x = ton(datei, filter_="highpass=f=250,lowpass=f=3800")
    for i in range(int(float(von) * 20), int(float(bis) * 20)):
        p = pegel(x[i * 800:(i + 1) * 800])
        print(f"{i / 20:5.2f} s {p:5.0f} dB {'█' * max(0, int((p + 60) / 2))}")


def dicht(plan, datei):
    d = json.loads(Path(plan).read_text())
    soll = " ".join(w[2] for s in d["stuecke"] for w in s["worte"])
    ist = " ".join(w[2] for w in erkenne(ton(datei), "de", False))
    print("GEPLANT ", soll, "\nERKANNT ", ist)
    log = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", datei, "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    print("Lautheit", re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1], "LUFS (Ziel -14), Spitze",
          re.findall(r"Peak:\s+(-?[\d.]+) dBFS", log)[-1], "dBFS (unter -1)")
    x, t = ton(datei, 48000), 0.0
    for s in d["stuecke"][:-1]:
        t += round((s["bis"] - s["von"]) * 24) / 24
        i = int(t * 48000)
        print(f"  Schnitt {t:5.2f} s: vorher {pegel(x[max(0, i - 9600):i - 2400]):.0f} dB, nachher {pegel(x[i + 3000:i + 10200]):.0f} dB")


def bild(aus, datei, *stellen):
    from PIL import Image, ImageDraw, ImageFont
    f = lambda g: ImageFont.truetype(SCHRIFT_UI, g)  # noqa: E731
    bilder = []
    with tempfile.TemporaryDirectory() as tmp:
        for t in stellen:
            p = Path(tmp) / "b.png"
            subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-ss", t, "-i", datei, "-frames:v", "1",
                            "-vf", "scale=1080:1920", str(p)], check=True)
            b = Image.open(p).convert("RGB")
            d = ImageDraw.Draw(b, "RGBA")
            d.text((330, 157), "Folge ich", font=f(40), fill="white", anchor="mm")
            d.text((620, 157), "Für dich", font=f(40), fill="white", anchor="mm")
            for y in (860, 1010, 1150, 1290, 1430):
                d.ellipse((945, y - 45, 1035, y + 45), fill=(255, 255, 255, 150))
            for y, zeile in ((1530, "@name"), (1590, "Beschreibung mit zwei Zeilen und"), (1640, "#hashtags …")):
                d.text((45, y), zeile, font=f(38), fill="white")
            d.text((20, 20), f"{t} s", font=f(34), fill="lime")
            bilder.append(b.resize((300, 533)))
    je = min(9, len(bilder))
    bogen = Image.new("RGB", (je * 300, -(-len(bilder) // je) * 533))
    for i, b in enumerate(bilder):
        bogen.paste(b, (i % je * 300, i // je * 533))
    bogen.save(aus, quality=90)
    print("Bogen:", aus)


BEFEHLE = {"tempo": (tempo, 1), "anfang": (anfang, 3), "dicht": (dicht, 2), "bild": (bild, 3)}

if __name__ == "__main__":
    name, werte = (sys.argv[1:2] or [""])[0], sys.argv[2:]
    if name not in BEFEHLE or len(werte) < BEFEHLE[name][1]:
        sys.exit(__doc__)
    BEFEHLE[name][0](*werte)
