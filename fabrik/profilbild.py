"""Profilbild fuer Instagram/TikTok aus "Zwanzig Cent, Teil 1" bauen (ohne Credits).

Aufruf: python3 fabrik/profilbild.py <einzelbild.png> <ausgabe.png>
Das Einzelbild muss ohne Schrift sein (Teil 1, rund 2,5 s).
Rechts wird unscharfer Hintergrund angefuegt, damit der ganze Kopf in den Kreis passt.
"""
import sys, cv2, numpy as np
from PIL import Image, ImageFilter, ImageEnhance

im = cv2.imread(sys.argv[1])
G, OBEN = 1300, 64
extra = G - im.shape[1]
streifen = cv2.resize(im[:, 1000:1080][:, ::-1], (extra, im.shape[0]), interpolation=cv2.INTER_CUBIC)
breit = np.hstack([im, cv2.GaussianBlur(streifen, (0, 0), 14)])
g = np.zeros(G, np.float32); g[1040:1120] = 1          # Naht weich ueberblenden
g = cv2.GaussianBlur(g[None], (0, 0), 18)[0][None, :, None]
breit = (breit * (1 - g) + cv2.GaussianBlur(breit, (0, 0), 12) * g).astype(np.uint8)
p = Image.fromarray(cv2.cvtColor(breit[OBEN:OBEN + G], cv2.COLOR_BGR2RGB)).resize((1080, 1080), Image.LANCZOS)
p = ImageEnhance.Brightness(p).enhance(1.10)
p = ImageEnhance.Contrast(p).enhance(1.05)
p = ImageEnhance.Color(p).enhance(1.08)
p.filter(ImageFilter.UnsharpMask(1.6, 50, 2)).save(sys.argv[2])
