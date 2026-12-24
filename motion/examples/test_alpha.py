"""Check that transparency survives ProRes 4444: write known alpha, read it back, compare."""
import subprocess
import sys
import numpy as np
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import motionkit as mk

path = sys.argv[1] if len(sys.argv) > 1 else "alpha_test.mov"
levels = [0, 32, 64, 128, 191, 255]


def draw(n, t):
    frame = mk.canvas((0, 0, 0, 0))                       # fully transparent
    for i, a in enumerate(levels):                        # orange bars, each with a different alpha
        bar = np.full((1200, 180, 4), (255, 128, 0, 255), np.uint8)
        frame[300:1500, i * 180:(i + 1) * 180] = mk.premultiply(np.dstack([bar[..., :3], np.full((1200, 180), a, np.uint8)]))
    return frame


mk.render(draw, 1.0, path, alpha=True)
raw = subprocess.run([mk.ffmpeg_path(), "-loglevel", "error", "-ss", "0.5", "-i", path, "-frames:v", "1",
                      "-vf", "scale=in_color_matrix=bt709:in_range=tv", "-pix_fmt", "rgba", "-f", "rawvideo", "-"],
                     stdout=subprocess.PIPE, check=True).stdout
back = np.frombuffer(raw, np.uint8).reshape(mk.H, mk.W, 4)
worst = 0
for i, a in enumerate(levels):
    r, g, b, got = back[900, i * 180 + 90]
    worst = max(worst, abs(int(got) - a))
    print("alpha written %3d  read %3d   colour read (%d, %d, %d), written (255, 128, 0)" % (a, got, r, g, b))
print("PASS" if worst <= 2 else "FAIL", "- largest alpha error", worst)
