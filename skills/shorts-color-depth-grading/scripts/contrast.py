#!/usr/bin/env python3
"""WCAG contrast ratio between text and background colours, or text vs a video region.

Usage:
  python3 contrast.py '#ffffff' '#e4e3e5'
  python3 contrast.py '#ffffff' VIDEO TIME X Y W H     # worst case over the region (p95 luminance)
Pass: >= 4.5 (normal text), >= 3.0 (large text: 18 pt, or 14 pt bold) — WCAG 2.2 SC 1.4.3.
"""
import io, subprocess, sys
import numpy as np


def lin(c):
    c = np.asarray(c, dtype=float) / 255
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def lum(rgb):
    r, g, b = np.moveaxis(lin(rgb), -1, 0)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def hex2rgb(h):
    h = h.lstrip('#'); return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def ratio(l1, l2):
    hi, lo = max(l1, l2), min(l1, l2); return (hi + 0.05) / (lo + 0.05)


text = lum(hex2rgb(sys.argv[1]))
if len(sys.argv) == 3:
    bg = lum(hex2rgb(sys.argv[2])); r = ratio(text, bg)
else:
    from PIL import Image
    v, t, x, y, w, h = sys.argv[2], sys.argv[3], *map(int, sys.argv[4:8])
    png = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', t, '-i', v, '-frames:v', '1', '-vf',
                          f'crop={w}:{h}:{x}:{y}', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
    px = lum(np.asarray(Image.open(io.BytesIO(png)).convert('RGB')).reshape(-1, 3))
    # worst case: light text vs the brightest 5 % of the region, dark text vs the darkest 5 %
    bg = np.percentile(px, 95) if text >= 0.5 else np.percentile(px, 5)
    r = ratio(text, bg)
print(f'contrast {r:.2f}:1  normal-text {"PASS" if r >= 4.5 else "FAIL"}  large-text {"PASS" if r >= 3 else "FAIL"}')
