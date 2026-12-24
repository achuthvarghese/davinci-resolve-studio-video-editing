"""Shared helpers: find FFmpeg, read a file's facts, write transparent or plain video."""
import re
import subprocess
import sys
from pathlib import Path

import imageio_ffmpeg

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()


def stop(message):
    sys.exit("Stopped: " + message)


def run(args):
    """Run FFmpeg and return its log. Stops with FFmpeg's own words if it fails."""
    p = subprocess.run([FFMPEG, "-hide_banner", "-nostdin", *map(str, args)],
                       stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    log = p.stderr.decode("utf-8", "replace")
    if p.returncode:
        stop("FFmpeg failed.\n" + "\n".join(log.strip().splitlines()[-8:]))
    return log


def new_file(path, overwrite=False):
    path = Path(path).expanduser()
    if path.exists() and not overwrite:
        stop(f"{path} already exists. Choose another name or add --overwrite.")
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def probe(path):
    """Size, frame rate, length, codec, transparency and sound, without needing ffprobe."""
    path = Path(path).expanduser()
    if not path.is_file():
        stop(f"file not found: {path}")
    p = subprocess.run([FFMPEG, "-hide_banner", "-nostdin", "-i", str(path)],
                       stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    log = p.stderr.decode("utf-8", "replace")
    info = dict(path=str(path), width=0, height=0, fps=0.0, seconds=0.0, video=None, pixels="",
                alpha=False, hdr=False, audio=None)
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", log)
    if m:
        info["seconds"] = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])
    v = next((l for l in log.splitlines() if "Video:" in l and "attached pic" not in l), None)
    if v:
        info["video"] = re.search(r"Video: (\w+)", v)[1]
        size = re.search(r", (\d{2,5})x(\d{2,5})", v)
        info["width"], info["height"] = int(size[1]), int(size[2])
        rate = re.search(r"([\d.]+)(k?) fps", v) or re.search(r"([\d.]+)(k?) tbr", v)
        if rate:
            info["fps"] = float(rate[1]) * (1000 if rate[2] else 1)
        pixels = re.search(r"\b(yuva?j?\d{3}p\w*|gbra?p\w*|rgba\w*|argb\w*|bgra\w*|nv12|p010le|gray\w*)", v)
        info["pixels"] = pixels[1] if pixels else ""
        info["alpha"] = bool(re.match(r"yuva|gbrap|rgba|argb|bgra", info["pixels"]))
        info["hdr"] = "arib-std-b67" in v or "smpte2084" in v
        turn = re.search(r"rotation of (-?[\d.]+)", log)
        if turn and round(abs(float(turn[1]))) % 180 == 90:      # phone video stored sideways
            info["width"], info["height"] = info["height"], info["width"]
    a = re.search(r"Audio: (\w+)", log)
    info["audio"] = a[1] if a else None
    return info


class VideoWriter:
    """Pipe NumPy frames into FFmpeg.

    transparent=True : RGBA frames (normal, "straight" alpha) to ProRes 4444 .mov
    transparent=False: RGB frames to ProRes 422 HQ .mov, or high-quality H.264 for .mp4
    """

    def __init__(self, path, width, height, fps, transparent=False):
        self.path, self.shape = Path(path), (height, width, 4 if transparent else 3)
        colour = ["-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709",
                  "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]
        if transparent:
            if self.path.suffix.lower() != ".mov":
                stop("transparent video must be saved as .mov")
            codec = ["-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le",
                     "-alpha_bits", "16", "-vendor", "apl0"]
        elif self.path.suffix.lower() == ".mov":
            codec = ["-c:v", "prores_ks", "-profile:v", "hq", "-pix_fmt", "yuv422p10le", "-vendor", "apl0"]
        else:
            codec = ["-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p",
                     "-movflags", "+faststart"]
        self.p = subprocess.Popen(
            [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba" if transparent else "rgb24",
             "-s", f"{width}x{height}", "-r", str(fps), "-i", "-", *colour, *codec, str(self.path)],
            stdin=subprocess.PIPE)

    def write(self, frame):
        if frame.shape != self.shape or frame.dtype.name != "uint8":
            stop(f"frame is {frame.shape} {frame.dtype}, expected {self.shape} uint8")
        self.p.stdin.write(frame.tobytes())

    def close(self):
        self.p.stdin.close()
        if self.p.wait():
            stop("FFmpeg could not write " + str(self.path))
