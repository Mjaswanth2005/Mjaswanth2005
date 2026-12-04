#!/usr/bin/env python3
"""Turn assets/portrait.jpg into data/portrait.txt (ASCII art).

Run once, and again whenever the photo changes: pip install Pillow numpy
Assumes a mostly red background, which is treated as blank.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
COLS, ROWS = 100, 60
RAMP = "@%#*+=-:. "  # dark to light

img = Image.open(ROOT / "assets" / "portrait.jpg").convert("RGB")
rgb = np.array(img).astype(float)
r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
background = (r > 70) & (g < r * 0.28) & (b < r * 0.28)

gray = ImageEnhance.Contrast(img.convert("L")).enhance(1.15)
gray = np.array(gray.filter(ImageFilter.UnsharpMask(2, 180))).astype(float)
gray = 255 * np.clip((gray - 12) / 170, 0, 1) ** 0.6
gray[background] = 255

small = np.array(Image.fromarray(gray.astype(np.uint8)).resize((COLS, ROWS), Image.LANCZOS))
lines = ["".join(RAMP[int(v) * len(RAMP) // 256] for v in row) for row in small]
(ROOT / "data" / "portrait.txt").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
