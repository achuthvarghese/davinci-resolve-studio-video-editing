"""Measure why a voice may sound artificial, and point to the part to fix. Changes nothing.

Give it the voice alone: narration lines or a voice track, without music. Several files are read as one narration, in order.
  python video-toolkit/voice_check.py voice.wav
  python video-toolkit/voice_check.py line_01.wav line_02.wav line_03.wav

It reports pitch movement, pauses, tone, harsh "s" and level. The limits are working values, not standards.
It cannot hear whether a voice sounds human. Use it to find causes, then listen."""
import argparse
import re
import subprocess

import numpy as np

from _common import FFMPEG, probe, stop

RATE, HOP = 48000, 480                      # 10 ms steps


def load(path):
    if not probe(path)["audio"]:
        stop(f"{path} has no sound.")
    p = subprocess.run([FFMPEG, "-v", "error", "-nostdin", "-i", str(path), "-map", "0:a:0", "-ac", "1", "-ar", str(RATE),
                        "-f", "f32le", "-"], capture_output=True)
    x = np.frombuffer(p.stdout, np.float32).astype(np.float64)
    if p.returncode or len(x) < RATE // 2:
        stop(f"{path} could not be read, or is shorter than half a second.")
    if np.abs(x).max() < 1e-4:
        stop(f"{path} is silent.")
    return x


def stored_rate(path):
    log = subprocess.run([FFMPEG, "-hide_banner", "-nostdin", "-i", str(path)], capture_output=True).stderr.decode("utf-8", "replace")
    m = re.search(r"Audio:.*?(\d+) Hz", log)
    return int(m[1]) if m else 0


def levels(x):
    """Loudness of every 10 ms step, in dB."""
    n = len(x) // HOP
    return 20 * np.log10(np.sqrt((x[:n * HOP].reshape(n, HOP) ** 2).mean(1)) + 1e-9)


def pitch(x, loud):
    """Pitch in Hz for each step, NaN where there is no clear voice. Autocorrelation, 65 to 400 Hz."""
    y = x[:len(x) // 4 * 4].reshape(-1, 4).mean(1)          # 12 kHz is plenty for pitch
    rate, hop, size = RATE // 4, HOP // 4, 600
    window = np.hanning(size)
    own = np.fft.irfft(np.abs(np.fft.rfft(window, 2048)) ** 2)[:200]
    low, high = rate // 400, rate // 65
    out = np.full(len(loud), np.nan)
    for i in np.flatnonzero(loud):
        part = y[max(0, i * hop - size // 2):][:size]
        if len(part) < size:
            continue
        r = np.fft.irfft(np.abs(np.fft.rfft((part - part.mean()) * window, 2048)) ** 2)[:200]
        if r[0] <= 0:
            continue
        r = r / r[0] / (own / own[0])
        best = low + int(np.argmax(r[low:high]))
        if r[best] > 0.6:
            # the first strong peak, so the pitch is not read an octave too low
            peaks = [k for k in range(low + 1, best) if r[k] > 0.9 * r[best] and r[k] >= r[k - 1] and r[k] >= r[k + 1]]
            out[i] = rate / (peaks[0] if peaks else best)
    return out


def runs(mask):
    edge = np.flatnonzero(np.diff(np.r_[0, mask.astype(int), 0]))
    return list(zip(edge[::2], edge[1::2]))


def spectrum(x, loud):
    size, total = 4096, 0
    for i in np.flatnonzero(loud)[::4]:
        part = x[i * HOP:i * HOP + size]
        if len(part) == size:
            total = total + np.abs(np.fft.rfft(part * np.hanning(size))) ** 2
    if np.isscalar(total):
        stop("not enough speech to measure.")
    return np.fft.rfftfreq(size, 1 / RATE), total


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("files", nargs="+")
    a = p.parse_args()

    clips = [load(f) for f in a.files]
    rates = [stored_rate(f) for f in a.files]
    semis, pauses, noise, energy, freq = [], [], [], 0, None
    for x in clips:
        db = levels(x)
        top = np.percentile(db, 95)
        loud = db > top - 35
        f0 = pitch(x, loud)
        f0 = f0[~np.isnan(f0)]
        if len(f0) > 20:
            s = 12 * np.log2(f0 / np.median(f0))
            semis.append(s[np.abs(s) < 12])
        pauses += [(e - b) / 100 for b, e in runs(~loud) if b > 0 and e < len(loud) and e - b >= 12]
        noise += list(db[~loud])
        freq, part = spectrum(x, loud)
        energy = energy + part / part.sum()                # every line counts the same

    seconds = sum(map(len, clips)) / RATE
    found = []
    print(f"{len(clips)} file(s), {seconds:.1f} s of sound\n")

    def line(name, value, problem=None):
        print(f"{'LOOK' if problem else 'ok  '}  {name:<16}{value}")
        if problem:
            found.append(problem)

    db = 10 * np.log10(np.convolve(energy, np.ones(9) / 9, "same") + 1e-20)
    edge = min(freq[np.flatnonzero(db > db.max() - 55)[-1]], (min(rates) or RATE) / 2)      # where the sound really ends
    line("Sample rate", f"{min(rates)} Hz in the file, sound reaches about {edge / 1000:.1f} kHz",
         f"Almost nothing above {edge / 1000:.1f} kHz, which is typical of a voice made at 22 or 24 kHz. EQ cannot bring the rest back: "
         "prefer a 44.1 or 48 kHz voice." if edge < 13000 else None)
    if semis:
        s = np.concatenate(semis)
        spread = np.percentile(s, 90) - np.percentile(s, 10)
        line("Pitch movement", f"{spread:.1f} semitones (middle 80%)",
             "Pitch hardly moves, which sounds flat. Regenerate with more expression, or re-record." if spread < 4 else None)
    else:
        line("Pitch movement", "not measured: no clear voice found")
    if len(pauses) >= 4:
        mean, spread = np.mean(pauses), np.std(pauses) / np.mean(pauses)
        line("Pauses", f"{len(pauses)} found, average {mean:.2f} s, variation {spread:.0%}",
             "The pauses are nearly all the same length. Vary them by meaning." if spread < 0.25 else None)
    else:
        line("Pauses", f"{len(pauses)} found inside the files, too few to judge")
    if len(noise) >= 10:
        floor = np.median(noise)
        line("Pause floor", f"{floor:.0f} dBFS", "The gaps are almost digital silence. Put quiet room tone under the whole voice."
             if floor < -75 else None)

    def band(lo, hi):
        return 10 * np.log10(energy[(freq >= lo) & (freq < hi)].sum() / energy[(freq >= 100) & (freq < 4000)].sum() + 1e-12)

    line("Harsh s", f"{band(4500, 10000):.0f} dB against the body of the voice",
         "Strong energy at 4.5-10 kHz. De-ess a little." if band(4500, 10000) > -12 else None)
    peak = 20 * np.log10(max(np.abs(x).max() for x in clips))
    line("Peak", f"{peak:.1f} dBFS", "Peaks touch the maximum and may be clipped. Export the voice again, quieter." if peak > -0.3 else None)
    body = [np.percentile(levels(x), 80) for x in clips]
    if len(body) > 1:
        gap = max(body) - min(body)
        line("Line to line", f"{gap:.1f} dB between the loudest and quietest file",
             "Lines differ in level. Match them before compressing." if gap > 4 else None)

    print("\nWhat to do" if found else "\nNothing stood out. Listen for wrong stress, missing breaths and odd words, which this cannot measure.")
    for n, text in enumerate(found, 1):
        print(f"{n}. {text}")


if __name__ == "__main__":
    main()
