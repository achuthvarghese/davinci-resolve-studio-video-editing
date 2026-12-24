#!/usr/bin/env python3
"""Sample the dominant saturated colour inside a crop of one frame.

Usage: python3 sample_color.py VIDEO TIME X Y W H [MIN_SAT=0.4] [MIN_VALUE=100]
Crop tightly around the text/graphic: whole frames pick up skin, clothes, lamps and logos.
Prints pixel count used and the median colour as #rrggbb.
"""
import io, subprocess, sys
import numpy as np
from PIL import Image

v, t, x, y, w, h = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:7])
smin = float(sys.argv[7]) if len(sys.argv) > 7 else 0.4
vmin = int(sys.argv[8]) if len(sys.argv) > 8 else 100
png = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', t, '-i', v, '-frames:v', '1',
                      '-vf', f'crop={w}:{h}:{x}:{y}', '-f', 'image2pipe', '-vcodec', 'png', '-'],
                     capture_output=True).stdout
a = np.asarray(Image.open(io.BytesIO(png)).convert('RGB')).reshape(-1, 3).astype(int)
mx, mn = a.max(1), a.min(1)
sel = a[((mx - mn) / np.maximum(mx, 1) > smin) & (mx > vmin)]
if len(sel) == 0:
    print('no pixels matched; lower MIN_SAT/MIN_VALUE or fix the crop')
else:
    print(len(sel), '#%02x%02x%02x' % tuple(np.median(sel, 0).astype(int)))
