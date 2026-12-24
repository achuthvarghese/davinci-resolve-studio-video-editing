"""Render every test and join them into one demo.
    python run_all.py [output folder] [name of joined file]"""
import importlib
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import motionkit as mk

NAMES = ["t1_blur_in", "t2_zoom_through", "t3_push_scene", "t4_paper_sticker", "t5_pills", "t6_letters",
         "t7_counter_ring", "t8_text_drum", "t9_indian_scripts"]


def main():
    here = Path(__file__).resolve().parent
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else here
    joined = Path(sys.argv[2]) if len(sys.argv) > 2 else here / "python-motion-demo.mp4"
    out.mkdir(parents=True, exist_ok=True)
    speeds = {}
    for name in NAMES:
        test = importlib.import_module(name)
        speeds[name] = round(mk.render(test.draw, test.SECONDS, out / (name + ".mp4")), 2)
    listing = out / "list.txt"
    listing.write_text("".join("file '%s.mp4'\n" % (out / n).resolve() for n in NAMES))
    subprocess.run([mk.ffmpeg_path(), "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(listing),
                    "-c", "copy", "-movflags", "+faststart", str(joined)], check=True)
    print(json.dumps(speeds, indent=1))


if __name__ == "__main__":
    main()
