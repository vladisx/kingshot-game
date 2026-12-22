#!/usr/bin/env python3
"""Download hero portraits into images/heroes/ as 96x96 PNGs. Needs: pip install pillow"""
import io
import pathlib
import urllib.request

from PIL import Image, ImageOps

BASE = "https://got-global-wiki.s3.us-west-1.amazonaws.com/wp-content/uploads/"
HEROES = {
    "olive": "2025/10/%E7%BB%84-1.png",
    "edwin": "2025/10/%E7%BB%84-4.png",
    "forrest": "2025/10/exec-82284738-d852-41e2-8617-eb0b27832fb8.png",
    "seth": "2025/10/%E7%BB%84-3.png",
    "quinn": "2025/10/%E7%BB%84-6.png",
    "diana": "2025/10/%E7%BB%84-8.png",
    "amane": "2025/10/%E7%BB%84-9.png",
    "yeonwoo": "2025/10/%E7%BB%84-10.png",
    "gordon": "2025/10/%E7%BB%84-5.png",
    "chenko": "2025/10/%E7%BB%84-7.png",
    "fahd": "2025/10/%E7%BB%84-11.png",
    "howard": "2025/10/%E7%B4%AB%E3%80%90.png",
    "saul": "2025/10/%E7%BB%84-20.png",
    "jabel": "2025/10/%E7%BB%84-24.png",
    "helga": "2025/10/%E7%BB%84-27.png",
    "amadeus": "2025/10/%E7%BB%84-25.png",
    "marlin": "2025/10/%E7%BB%84-19.png",
    "hilde": "2025/10/%E7%BB%84-23.png",
    "zoe": "2025/10/%E7%BB%84-17.png",
    "jaeger": "2025/10/%E7%BB%84-18.png",
    "petra": "2025/10/%E7%BB%84-21.png",
    "eric": "2025/10/%E7%BB%84-26.png",
    "rosa": "2025/10/%E7%BB%84-16.png",
    "margot": "2025/10/%E7%BB%84-22.png",
    "alcar": "2025/10/%E7%BB%84-15.png",
    "vivian": "2025/10/%E7%BB%84-12.png",
    "thrud": "2025/10/%E7%BB%84-13.png",
    "long-fei": "2025/10/%E7%BB%84-14.png",
    "yang": "2026/04/3-Yang.jpg",
    "sophia": "2026/04/2-Sophia.jpg",
    "triton": "2026/04/1-Triton.jpg",
    "wee-woo": "2026/05/WeeWoo.png",
    "ava": "2026/05/Ava.png",
    "charles": "2026/05/Charles.png",
}

out = pathlib.Path(__file__).parent / "images" / "heroes"
out.mkdir(parents=True, exist_ok=True)
for name, path in HEROES.items():
    try:
        request = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
        data = urllib.request.urlopen(request, timeout=30).read()
        image = ImageOps.fit(Image.open(io.BytesIO(data)).convert("RGBA"), (96, 96))
        image.save(out / f"{name}.png", optimize=True)
        print("ok    ", name)
    except Exception as error:
        print("FAILED", name, error)
