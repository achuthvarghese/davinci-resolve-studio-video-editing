"""Grades every EXR frame, joins the four shots and adds the sound. python assemble.py FRAMES_DIR SOUND.wav OUT.mp4"""
import sys, json, subprocess, numpy as np
from concurrent.futures import ProcessPoolExecutor
import cv2
from finish import finish
D, WAV, OUT = sys.argv[1:4]; LEN = [96, 92, 84, 140]; INFO = {s: json.load(open(f'{D}/cam{s}.json')) for s in range(1, 5)}; J = [(s, f) for s in range(1, 5) for f in range(LEN[s-1])]
def one(j):
    cv2.setNumThreads(1); s, f = j; im = finish(f'{D}/s{s}_{f:04d}.exr', INFO[s][str(f)], s, f); k = J.index(j); g = min(1, (k+1)/10, (len(J)-1-k)/22)
    return (im*max(0, g)).astype('u1').tobytes()
if __name__ == '__main__':
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x816', '-r', '24', '-i', '-', '-i', WAV, '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
        '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-shortest', OUT], stdin=subprocess.PIPE)
    with ProcessPoolExecutor(4) as ex:
        for b in ex.map(one, J, chunksize=2): p.stdin.write(b)
    p.stdin.close(); sys.exit(p.wait())
