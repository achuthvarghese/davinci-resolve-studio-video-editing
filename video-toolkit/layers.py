"""Save each graphic as its own transparent layer, so each can be moved or switched off in Resolve.

Use it from another script (see examples/title_layers.py):

    from layers import export_layers
    export_layers("renders/day1", 1920, 1080, 30, 5.0, {"title": draw_title, "counter": draw_counter})

Each draw function gets the time in seconds and returns an RGBA uint8 array (height, width, 4)
with normal alpha, or None when nothing shows. Every file is full frame and the same length,
so in Resolve you put them all at the same start time, one track above another.
layers.json lists when each one is visible."""
import json
from pathlib import Path

import numpy as np

from _common import VideoWriter, new_file, stop


def timecode(frame, fps):
    base = round(fps)
    s, f = divmod(frame, base)
    return f"{s // 3600:02}:{s // 60 % 60:02}:{s % 60:02}:{f:02}"


def export_layers(folder, width, height, fps, seconds, layers, overwrite=False):
    folder = Path(folder).expanduser()
    manifest_path = new_file(folder / "layers.json", overwrite)
    total = round(seconds * fps)
    paths = [new_file(folder / f"{n:02}_{name}.mov", overwrite) for n, name in enumerate(layers, 1)]
    empty = np.zeros((height, width, 4), np.uint8)
    found = []
    for (name, draw), path in zip(layers.items(), paths):
        writer, spans, was = VideoWriter(path, width, height, fps, transparent=True), [], False
        for n in range(total):
            frame = draw(n / fps)
            frame = empty if frame is None else frame
            shown = bool(frame[..., 3].any())
            if shown and not was:
                spans.append([n, n])
            if shown:
                spans[-1][1] = n
            was = shown
            writer.write(frame)
        writer.close()
        if not spans:
            stop(f"layer '{name}' never shows anything.")
        found.append(dict(track=len(found) + 1, name=name, file=path.name, visible=[
            dict(first=timecode(a, fps), last=timecode(b, fps)) for a, b in spans]))
        print(f"{path}  visible " + ", ".join(f"{v['first']} to {v['last']}" for v in found[-1]["visible"]))
    manifest_path.write_text(json.dumps(dict(width=width, height=height, fps=fps, frames=total, layers=found),
                                        indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return manifest_path
