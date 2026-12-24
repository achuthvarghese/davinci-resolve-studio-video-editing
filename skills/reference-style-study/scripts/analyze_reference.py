#!/usr/bin/env python3
"""Measure the look and pace of reference videos.

Usage: python3 analyze_reference.py INDEX.txt [OUT.json]
INDEX.txt lines: LABEL PATH DURATION_SECONDS

Per video (last 4.5 s skipped to drop platform end cards):
  luma mean / p5 / p95, mean saturation, mean RGB of shadows (luma<0.25) and
  highlights (luma>0.7) = grade tint, 6-colour k-means palette with shares,
  scene changes per 10 s (ffmpeg scene>0.3), integrated loudness and LRA (EBU R128).
Needs: ffmpeg, numpy, pillow.
"""
import io, json, re, subprocess, sys
import numpy as np
from PIL import Image


def frames(path, end, n=40):
    out = []
    for k in range(n):
        t = end * k / n
        b = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', str(t), '-i', path,
                            '-frames:v', '1', '-vf', 'scale=96:-2', '-f', 'image2pipe',
                            '-vcodec', 'png', '-'], capture_output=True).stdout
        if b:
            out.append(np.asarray(Image.open(io.BytesIO(b)).convert('RGB'), dtype=np.float32) / 255)
    return out


def kmeans(X, k=6, it=20):
    rng = np.random.default_rng(0)
    C = X[rng.choice(len(X), k, replace=False)]
    for _ in range(it):
        lab = ((X[:, None] - C[None]) ** 2).sum(-1).argmin(1)
        for j in range(k):
            if (lab == j).any():
                C[j] = X[lab == j].mean(0)
    share = np.bincount(lab, minlength=k) / len(X)
    order = share.argsort()[::-1]
    return C[order], share[order]


def pace_and_loudness(path, end):
    r = subprocess.run(['ffmpeg', '-nostdin', '-t', str(end), '-i', path, '-vf',
                        "scale=160:-2,select='gt(scene,0.3)',showinfo", '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    cuts = len(re.findall(r'pts_time:', r))
    r2 = subprocess.run(['ffmpeg', '-nostdin', '-nostats', '-t', str(end), '-i', path,
                         '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = re.findall(r'I:\s+(-?[\d.]+) LUFS', r2)
    LRA = re.findall(r'LRA:\s+([\d.]+) LU', r2)
    return cuts, (float(I[-1]) if I else None), (float(LRA[-1]) if LRA else None)


def main():
    res = {}
    for line in open(sys.argv[1]):
        if not line.strip():
            continue
        name, path, dur = line.split()
        dur = float(dur)
        end = max(dur - 4.5, dur * 0.6)
        fr = frames(path, end)
        X = np.concatenate([f.reshape(-1, 3) for f in fr])
        r, g, b = X.T
        mx, mn = X.max(1), X.min(1)
        luma = 0.2126 * r + 0.7152 * g + 0.0722 * b
        sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)

        def avg(m):
            return (X[m].mean(0) * 255).round().astype(int).tolist() if m.any() else None

        C, share = kmeans(X[::7].copy())
        cuts, I, LRA = pace_and_loudness(path, end)
        res[name] = dict(
            measured_seconds=round(end, 1),
            luma_mean=round(float(luma.mean()), 3), luma_p5=round(float(np.percentile(luma, 5)), 3),
            luma_p95=round(float(np.percentile(luma, 95)), 3), sat_mean=round(float(sat.mean()), 3),
            shadow_rgb=avg(luma < 0.25), highlight_rgb=avg(luma > 0.7),
            palette=['#%02x%02x%02x' % tuple((c * 255).round().astype(int)) for c in C],
            palette_share=[round(float(s), 2) for s in share],
            scene_changes_per_10s=round(cuts / end * 10, 1), lufs_integrated=I, lra=LRA)
        print(name, json.dumps(res[name]), flush=True)
    if len(sys.argv) > 2:
        json.dump(res, open(sys.argv[2], 'w'), indent=1)


if __name__ == '__main__':
    main()
