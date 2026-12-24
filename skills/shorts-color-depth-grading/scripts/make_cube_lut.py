#!/usr/bin/env python3
"""Write a 3D LUT (.cube) for FFmpeg's lut3d filter from a few grade parameters.

Usage: python3 make_cube_lut.py OUT.cube [--preset NAME] [--size 33] [key=value ...]
Presets: neutral, teal-orange, warm-lowkey, clean-bright, mono-accent, vintage
Keys (override preset): contrast, pivot, sat, shadow_r/g/b, highlight_r/g/b,
                        lift, gain, keep_hue (degrees, mono-accent only), fade (0-1 black lift)

Order of operations per colour: lift/gain -> contrast S-curve around pivot ->
split-tone (shadows / highlights, weighted by luma) -> saturation -> optional mono-accent.
Apply in FFmpeg:  -vf "lut3d=file=OUT.cube:interp=tetrahedral"
"""
import sys
import numpy as np

PRESETS = {
    'neutral': {},
    'teal-orange': dict(contrast=1.15, sat=1.08, shadow_r=-0.03, shadow_g=0.01, shadow_b=0.05,
                        highlight_r=0.05, highlight_g=0.02, highlight_b=-0.04),
    'warm-lowkey': dict(contrast=1.2, pivot=0.35, sat=1.05, gain=0.95, shadow_b=0.02,
                        highlight_r=0.04, highlight_g=0.015, highlight_b=-0.03),
    'clean-bright': dict(contrast=1.05, lift=0.02, gain=1.02, sat=0.95),
    'mono-accent': dict(contrast=1.1, sat=1.0, keep_hue=0),   # keep reds, grey the rest
    'vintage': dict(contrast=0.9, fade=0.06, sat=0.8, shadow_g=0.02, highlight_r=0.03,
                    highlight_g=0.02, highlight_b=-0.04),
}


def grade(rgb, p):
    x = rgb * p.get('gain', 1.0) + p.get('lift', 0.0)
    pivot, c = p.get('pivot', 0.5), p.get('contrast', 1.0)
    x = np.clip(x, 0, 1)
    x = pivot + (x - pivot) * c                                   # linear contrast around pivot
    x = np.clip(x, 0, 1)
    luma = (0.2126 * x[..., 0] + 0.7152 * x[..., 1] + 0.0722 * x[..., 2])[..., None]
    sh = np.clip(1 - luma / 0.5, 0, 1); hi = np.clip((luma - 0.5) / 0.5, 0, 1)
    x = x + sh * np.array([p.get('shadow_r', 0), p.get('shadow_g', 0), p.get('shadow_b', 0)])
    x = x + hi * np.array([p.get('highlight_r', 0), p.get('highlight_g', 0), p.get('highlight_b', 0)])
    luma = (0.2126 * x[..., 0] + 0.7152 * x[..., 1] + 0.0722 * x[..., 2])[..., None]
    s = p.get('sat', 1.0)
    if 'keep_hue' in p:                                           # desaturate all but one hue band
        mx, mn = x.max(-1), x.min(-1); d = np.maximum(mx - mn, 1e-6)
        r, g, b = x[..., 0], x[..., 1], x[..., 2]
        h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
        dist = np.minimum(abs(h - p['keep_hue']), 360 - abs(h - p['keep_hue']))
        s_map = np.clip(1 - (dist - 20) / 20, 0, 1)[..., None] * s
        x = luma + (x - luma) * s_map
    else:
        x = luma + (x - luma) * s
    f = p.get('fade', 0.0)
    x = f + x * (1 - f)
    return np.clip(x, 0, 1)


def main():
    out = sys.argv[1]; args = sys.argv[2:]
    size, params = 33, {}
    i = 0
    while i < len(args):
        if args[i] == '--preset': params.update(PRESETS[args[i + 1]]); i += 2
        elif args[i] == '--size': size = int(args[i + 1]); i += 2
        else:
            k, v = args[i].split('='); params[k] = float(v); i += 1
    g = np.linspace(0, 1, size)
    b, gg, r = np.meshgrid(g, g, g, indexing='ij')            # .cube: red varies fastest
    rgb = np.stack([r, gg, b], -1).reshape(-1, 3)
    res = grade(rgb, params)
    with open(out, 'w') as fh:
        fh.write(f'TITLE "generated"\nLUT_3D_SIZE {size}\n')
        for v in res:
            fh.write('%.6f %.6f %.6f\n' % tuple(v))
    print(out, size, params)


if __name__ == '__main__':
    main()
