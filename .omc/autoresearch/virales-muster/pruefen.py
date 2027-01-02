import json, pathlib
t = (pathlib.Path(__file__).parents[3] / "posten/GELERNT.md").read_text(encoding="utf-8").split("## 54.")[1]
# 8271 bis 8280 sind im Text als Bereich genannt
fehlt = [n for n in "7654 7656 8193 8194 8195 8211 8270 8281 8300".split() if n not in t]
for l, g, s in [(258281, 13025, 18560), (160268, 18333, 16793), (115003, 23461, 8358)]:
    for w in (g, s):
        z = f"{w / l * 100:.1f}".replace(".", ",")
        if z not in t: fehlt.append(z)
print(json.dumps({"pass": not fehlt, "fehlt": fehlt}))
