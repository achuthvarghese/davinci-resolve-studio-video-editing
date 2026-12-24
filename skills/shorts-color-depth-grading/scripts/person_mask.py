#!/usr/bin/env python3
"""Per-frame person mask (white = person) for a 1080x1920 video, written as an FFV1 grey video.

Usage: python3 person_mask.py MODEL.tflite IN.mp4 OUT_mask.mkv
Model: selfie_segmentation.tflite from the npm package @mediapipe/selfie_segmentation
(package license Apache-2.0), fetched with:  npm pack @mediapipe/selfie_segmentation
Needs: ai-edge-litert (pip), numpy, pillow, ffmpeg. Input must be 1080x1920 30 fps
(edit W, H and -r for other sizes). Tested 18 Dec 2026: 120 frames in ~2.6 s in a cloud sandbox.
Temporal EMA smooths flicker; the threshold ramp tightens the soft edge.
"""
import subprocess, numpy as np, sys
from ai_edge_litert.interpreter import Interpreter
from PIL import Image
W,H=1080,1920
it=Interpreter(model_path=sys.argv[1]); it.allocate_tensors()
i=it.get_input_details()[0]; o=it.get_output_details()[0]
dec=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-i',sys.argv[2],'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','gray','-s',f'{W}x{H}','-r','30','-i','-','-c:v','ffv1','-pix_fmt','gray',sys.argv[3]],stdin=subprocess.PIPE)
ema=None; n=0
while True:
    b=dec.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    im=Image.frombuffer('RGB',(W,H),b)
    x=np.asarray(im.resize((256,256),Image.BILINEAR),dtype=np.float32)/255.
    it.set_tensor(i['index'],x[None]); it.invoke(); m=it.get_tensor(o['index'])[0,...,0]
    ema=m if ema is None else 0.6*m+0.4*ema          # temporal smoothing against flicker
    mm=np.clip((ema-0.35)/0.3,0,1)                     # tighten soft edge
    big=Image.fromarray((mm*255).astype('uint8')).resize((W,H),Image.BICUBIC)
    enc.stdin.write(big.tobytes()); n+=1
enc.stdin.close(); enc.wait(); print('frames',n)
