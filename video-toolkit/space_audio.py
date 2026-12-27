"""Place sounds around the listener and save normal stereo that feels three-dimensional on headphones.

    python video-toolkit/space_audio.py scene.json -o renders/space.wav

The result is ordinary stereo, so it survives YouTube, Shorts and Reels. It is not Dolby Atmos.
On a phone speaker most of the effect is lost, so the tool also reports what a mono listener would lose.

scene.json (paths are relative to the scene file):
{ "seconds": 12,
  "sounds": [
    {"file": "voice.wav", "place": "centre"},
    {"file": "rain.wav",  "place": "wide", "gain": -8},
    {"file": "car.wav",   "from": -90, "to": 90, "start": 3, "distance": 2} ] }

place     centre: untouched in both ears (speech). wide: a stereo bed. Leave it out to use angles.
from, to  degrees: 0 front, 90 right, 180 behind, -90 left. "to" makes it move over the length of the sound.
distance  1 is close. Larger is quieter, duller and has more room.
gain      dB.   start: seconds.

The head is a simple sphere (Brown and Duda's model), so left, right and near, far work better than front and back."""
import argparse
import json
import subprocess
from pathlib import Path

import numpy as np

from _common import FFMPEG, new_file, probe, stop

RATE, BLOCK = 48000, 2048
HEAD, SOUND = 0.0875, 343.0                 # head radius in metres, speed of sound


def load(path):
    if not probe(path)["audio"]:
        stop(f"{path} has no sound.")
    p = subprocess.run([FFMPEG, "-v", "error", "-nostdin", "-i", str(path), "-map", "0:a:0", "-ac", "2", "-ar", str(RATE),
                        "-f", "f32le", "-"], capture_output=True)
    if p.returncode or not p.stdout:
        stop(f"{path} could not be read.")
    return np.frombuffer(p.stdout, np.float32).reshape(-1, 2).astype(np.float64)


def ear_filter(angle, side, w):
    """What one ear (side: -1 left, 1 right) receives from a sound at this angle."""
    from_ear = np.degrees(np.arccos(np.clip(np.cos(np.radians(angle - 90 * side)), -1, 1)))
    t = np.radians(from_ear)
    delay = HEAD / SOUND * (1 - np.cos(t) if from_ear < 90 else 1 + t - np.pi / 2)
    a = 1.05 + 0.95 * np.cos(np.radians(from_ear / 150 * 180))
    w0 = SOUND / HEAD
    shadow = (1 + 1j * w * a / (2 * w0)) / (1 + 1j * w / (2 * w0))
    behind = max(0.0, -np.cos(np.radians(angle)))           # the outer ear dulls sound from behind
    dull = 1 / (1 + behind * (w / (2 * np.pi * 7000)) ** 2) ** 0.5
    return shadow * dull * np.exp(-1j * w * delay)


def place(x, start, end, distance):
    """Mono in, two ears out. Short overlapping blocks let the angle change smoothly."""
    hop, size = BLOCK // 2, BLOCK * 2
    w = 2 * np.pi * np.fft.rfftfreq(size, 1 / RATE)
    window = np.hanning(BLOCK + 1)[:-1]
    air = 1 / (1 + (w / (2 * np.pi * 16000 / max(distance, 1) ** 0.5)) ** 2) ** 0.5
    padded = np.concatenate([np.zeros(hop), x, np.zeros(BLOCK)])
    out = np.zeros((len(padded) + size, 2))
    for i in range(0, len(padded) - BLOCK + 1, hop):
        angle = start + (end - start) * min(1.0, i / max(1, len(x)))
        spectrum = np.fft.rfft(padded[i:i + BLOCK] * window, size) * air
        for ear, side in enumerate((-1, 1)):
            out[i:i + size, ear] += np.fft.irfft(spectrum * ear_filter(angle, side, w), size)
    return out[hop:hop + len(x) + BLOCK] / max(distance, 1)


def room(x, amount, seed=3):
    """A small, quiet room, different in each ear. Same random numbers every time."""
    n = int(0.35 * RATE)
    t = np.arange(n) / RATE
    rng = np.random.default_rng(seed)
    out = np.empty((len(x) + n, 2))
    size = len(x) + n
    for ear in (0, 1):
        tail = rng.standard_normal(n) * np.exp(-t / 0.07) * (t > 0.012)
        tail = np.convolve(tail, np.ones(6) / 6, "same")
        tail /= np.sqrt((tail ** 2).sum())
        out[:, ear] = np.fft.irfft(np.fft.rfft(x, size) * np.fft.rfft(tail, size), size) * amount
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("scene", type=Path)
    p.add_argument("-o", "--out", required=True, help=".wav")
    p.add_argument("--overwrite", action="store_true")
    a = p.parse_args()
    if not a.scene.is_file():
        stop(f"file not found: {a.scene}")
    scene = json.loads(a.scene.read_text(encoding="utf-8"))
    if not scene.get("sounds"):
        stop('the scene needs a list called "sounds".')
    out = new_file(a.out, a.overwrite)
    if out.suffix.lower() != ".wav":
        stop("save as .wav")

    parts = []
    for s in scene["sounds"]:
        x = load(a.scene.parent / s["file"])
        where = s.get("place")
        if where not in (None, "centre", "wide"):
            stop(f'"place" must be centre or wide, not {where}.')
        if where == "centre":
            y = x.mean(1, keepdims=True).repeat(2, 1)
        elif where == "wide":
            y = x
            if np.abs(x[:, 0] - x[:, 1]).max() < 1e-4:       # a mono recording: give each ear its own part of it
                y = np.stack([x[:, 0], np.roll(x[:, 0], len(x) // 2)], 1)
        else:
            start, distance = float(s.get("from", 0)), float(s.get("distance", 1))
            mono = x.mean(1)
            y = place(mono, start, float(s.get("to", start)), distance)
            r = room(mono, min(0.5, 0.06 * distance) / max(distance, 1))
            n = max(len(y), len(r))
            y = np.pad(y, ((0, n - len(y)), (0, 0))) + np.pad(r, ((0, n - len(r)), (0, 0)))
        parts.append((int(float(s.get("start", 0)) * RATE), y * 10 ** (float(s.get("gain", 0)) / 20)))

    length = int(scene["seconds"] * RATE) if "seconds" in scene else max(i + len(y) for i, y in parts)
    mix = np.zeros((length, 2))
    for i, y in parts:
        y = y[:max(0, length - i)]
        mix[i:i + len(y)] += y
    fade = min(length, int(0.02 * RATE))
    mix[length - fade:] *= np.linspace(1, 0, fade)[:, None]
    peak = np.abs(mix).max()
    if peak < 1e-5:
        stop("the result is silent.")
    if peak > 0.8:
        mix *= 0.8 / peak

    subprocess.run([FFMPEG, "-v", "error", "-y", "-f", "f32le", "-ar", str(RATE), "-ac", "2", "-i", "-",
                    "-c:a", "pcm_s24le", str(out)], input=mix.astype(np.float32).tobytes(), check=True)
    both = 10 * np.log10((mix ** 2).mean())
    mono = 10 * np.log10((mix.mean(1) ** 2).mean() + 1e-12)
    print(f"Saved {out}: {length / RATE:.1f} s, stereo, 48 kHz")
    print(f"In mono the whole mix is {both - mono:.1f} dB quieter (0 = nothing lost, 3 = two unrelated sides).")
    if both - mono > 3.5:
        print("LOOK: the two sides cancel each other. Listen in mono before using it.")
    print("Now set the loudness of the finished video, and listen on headphones and on a phone speaker.")


if __name__ == "__main__":
    main()
