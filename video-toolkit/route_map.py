"""Animated travel map drawn from real coordinates. No account, key or internet needed.

    python route_map.py examples/kerala.json -o renders/kerala_map.mov
    python route_map.py examples/kerala.json --still 5 -o renders/look.png     # one frame, to check the design

It starts wide, zooms to the trip, then draws the route from stop to stop.
A stop may also have "fly": true (arrive by plane) and "zoom_in": true (after arriving here, the
camera moves in on the stops that follow). See examples/multi_country.json.
The trip file sets the stops as [longitude, latitude]. The line between stops is a gentle curve,
NOT the real road. For the real path, add "gpx": "track.gpx" (path relative to the trip file).

.mov makes ProRes 422 HQ, .mp4 makes H.264. "transparent": true in the trip file leaves the sea
empty and makes ProRes 4444, to lay over footage."""
import argparse
import json
import math
from pathlib import Path
from xml.etree import ElementTree

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from _common import VideoWriter, new_file, stop

HERE = Path(__file__).resolve().parent
FONTS = [("/System/Library/Fonts/HelveticaNeue.ttc", 1), ("/System/Library/Fonts/Helvetica.ttc", 1),
         ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 0)]
DEFAULTS = dict(
    size=[1920, 1080], fps=30, highlight="IND", transparent=False, font=None, gpx=None, states=True,
    colours=dict(sea="#16323f", land="#27505c", highlight="#3a6f73", border="#7fa9a8", state="#5a8c8d",
                 route="#ffb347", text="#ffffff"),
    timing=dict(wide=0.6, zoom=2.0, leg=1.3, pause=0.35, hold=2.0), wide_degrees=26, wide_at=None, padding=0.24)
# A small aeroplane pointing right, 2 units long.
PLANE = np.array([(1, 0), (.8, .11), (.3, .12), (-.2, .85), (-.42, .85), (-.15, .12), (-.65, .1), (-.85, .38), (-1, .38), (-.88, 0),
                  (-1, -.38), (-.85, -.38), (-.65, -.1), (-.15, -.12), (-.42, -.85), (-.2, -.85), (.3, -.12), (.8, -.11)])
_fonts = {}


def ease(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def load_font(size, path=None):
    key = (int(size), path)
    if key not in _fonts:
        for file, index in ([(path, 0)] if path else FONTS):
            if Path(file).exists():
                _fonts[key] = ImageFont.truetype(file, int(size), index=index)
                break
        else:
            stop(f"font not found: {path}" if path else "no font found. Set \"font\" in the trip file.")
    return _fonts[key]


def rgb(text):
    return tuple(int(text.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))


def mercator(lonlat):
    a = np.asarray(lonlat, np.float64)
    lat = np.radians(np.clip(a[..., 1], -84, 84))
    return np.stack([a[..., 0], -np.degrees(np.log(np.tan(np.pi / 4 + lat / 2)))], -1)


def spline(points, steps=60):
    """A smooth line through every point; returns the line and the index of each point on it."""
    p = np.vstack([2 * points[0] - points[1], points, 2 * points[-1] - points[-2]])
    t = np.linspace(0, 1, steps, endpoint=False)[:, None]
    parts = [0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t**2 + (3 * b - a - 3 * c + d) * t**3)
             for a, b, c, d in zip(p, p[1:], p[2:], p[3:])]
    return np.vstack(parts + [points[-1:]]), [i * steps for i in range(len(points))]


def arcs(points, fly, steps=60):
    """One bent line per leg. Going and coming back bend apart, so a return trip stays visible."""
    t = np.linspace(0, 1, steps, endpoint=False)[:, None]
    parts = []
    for a, b, plane in zip(points, points[1:], fly[1:]):
        side = np.array([b[1] - a[1], a[0] - b[0]]) * (0.20 if plane else 0.08)
        if plane and side[1] > 0:                              # flights bend towards the top of the map
            side = -side
        mid = (a + b) / 2 + side * 2
        parts.append((1 - t)**2 * a + 2 * t * (1 - t) * mid + t**2 * b)
    return np.vstack(parts + [points[-1:]]), [i * steps for i in range(len(points))]


def read_gpx(path, stops):
    pts = [(float(e.get("lon")), float(e.get("lat"))) for e in ElementTree.parse(path).iter()
           if e.tag.split("}")[-1] in ("trkpt", "rtept")]
    if len(pts) < 2:
        stop(f"no track found in {path}")
    line = mercator(pts)
    marks, start = [], 0
    for s in stops:                          # nearest track point to each stop, never going backwards
        start += int(np.argmin(((line[start:] - s) ** 2).sum(1)))
        marks.append(start)
    if len(set(marks)) < len(marks):
        stop("the stops are not in the same order as the GPX track.")
    return line, marks


class Map:
    def __init__(self, trip, base):
        for key in trip:
            if key not in DEFAULTS and key != "stops":
                stop(f"unknown setting in the trip file: {key}")
        c = {**DEFAULTS, **trip}
        for key in ("colours", "timing"):
            c[key] = {**DEFAULTS[key], **trip.get(key, {})}
        self.c, (self.w, self.h) = c, c["size"]
        self.col = {k: rgb(v) for k, v in c["colours"].items()}
        self.stops = c.get("stops") or []
        if len(self.stops) < 2:
            stop("the trip needs at least two stops.")
        for s in self.stops:
            if not (-180 <= s["at"][0] <= 180 and -84 <= s["at"][1] <= 84):
                stop(f"{s['name']}: \"at\" must be [longitude, latitude].")
        pts = mercator([s["at"] for s in self.stops])
        self.fly = [bool(s.get("fly")) for s in self.stops]
        names = [s["name"] for s in self.stops]
        self.repeat = [n in names[:i] for i, n in enumerate(names)]       # label a place only once
        if c["gpx"]:
            self.line, self.marks = read_gpx(base / c["gpx"], pts)
        else:
            self.line, self.marks = arcs(pts, self.fly) if any(self.fly + self.repeat) else spline(pts)
        self.unit = min(self.w, self.h) / 1080
        with np.load(HERE / "data" / "world_map.npz") as f:
            d = {k: f[k] for k in f.files}                         # read once: each f[k] unpacks the file again
        cut = lambda k: [mercator(d[k][a:b]) for a, b in zip(d[k + "_i"], d[k + "_i"][1:])]
        self.land, self.state, self.lake = cut("land"), cut("state"), cut("lake")
        self.code = d["land_c"]
        self.lit = [c["highlight"]] if isinstance(c["highlight"], str) else c["highlight"] or []
        for code in self.lit:
            if code not in self.code:
                stop(f"highlight must be a three-letter country code such as IND, not {code}")
        self.box = {id(g): (*g.min(0), *g.max(0)) for g in self.land + self.state + self.lake}
        # One camera view per group of stops; a new group starts at each "zoom_in" stop.
        last = len(self.stops) - 1
        cuts = [0] + [i for i, s in enumerate(self.stops) if s.get("zoom_in") and 0 < i < last] + [last]
        t, now = c["timing"], c["timing"]["wide"]
        views, self.begin = [], []
        for first, end in zip(cuts, cuts[1:]):
            part = self.line[self.marks[first]:self.marks[end] + 1]
            lo, hi = part.min(0), part.max(0)
            scale = max((hi - lo) / (np.array([self.w, self.h]) * (1 - 2 * c["padding"])))
            views.append((now, (lo + hi) / 2, max(scale, 0.35 / self.w)))              # degrees per pixel
            now += t["zoom"]
            for n in range(first, end):
                self.begin.append(now)
                now += self.leg(n) + t["pause"]
        far = c["wide_degrees"] / min(self.w, self.h)
        if not c["wide_at"]:
            far = max(far, views[0][2])
        wide = mercator(c["wide_at"]) if c["wide_at"] else views[0][1]
        self.cuts = cuts
        self.views = [(-t["zoom"], wide, far)] + views                    # (when the move starts, centre, scale)
        self.seconds = now + t["hold"]
        self.length = np.r_[0, np.cumsum(np.hypot(*np.diff(self.line, axis=0).T))]

    def leg(self, n):
        """Seconds for the leg that starts at stop n; the stop it ends at may set its own "seconds"."""
        return self.stops[n + 1].get("seconds", self.c["timing"]["leg"])

    def camera(self, t):
        i = max(n for n, v in enumerate(self.views) if v[0] <= t or n == 0)
        start, mid, scale = self.views[i]
        if i == 0:
            return mid, scale
        _, mid0, scale0 = self.views[i - 1]
        k = ease((t - start) / self.c["timing"]["zoom"])
        now = math.exp(math.log(scale0) * (1 - k) + math.log(scale) * k)
        near_end = abs(scale0 - scale) < 0.2 * max(scale0, scale)
        k = k if near_end else (now - scale0) / (scale - scale0)          # slide in step with the zoom
        return mid0 + (mid - mid0) * k, now

    def pixels(self, g, scale):
        return (g - self.mid) / scale + [self.w / 2, self.h / 2]

    def seen(self, shapes, scale):
        half = np.array([self.w, self.h]) * scale / 2 * 1.05
        x0, y0, x1, y1 = *(self.mid - half), *(self.mid + half)
        for g in shapes:
            b = self.box[id(g)]
            if b[2] > x0 and b[0] < x1 and b[3] > y0 and b[1] < y1:
                yield g, np.round(np.clip(self.pixels(g, scale), -60000, 60000) * 16).astype(np.int32)

    def base_map(self, scale):
        """Land, borders and state lines. Drawn again only while the camera moves."""
        u, aa = self.unit, cv2.LINE_AA
        im = np.empty((self.h, self.w, 3), np.uint8)
        im[:] = self.col["sea"]
        alpha = np.zeros((self.h, self.w), np.uint8)
        codes = {id(g): k for g, k in zip(self.land, self.code)}
        shapes = list(self.seen(self.land, scale))
        for g, p in shapes:
            cv2.fillPoly(im, [p], self.col["highlight" if codes[id(g)] in self.lit else "land"], aa, 4)
            cv2.fillPoly(alpha, [p], 255, aa, 4)
        for g, p in self.seen(self.lake, scale):
            cv2.fillPoly(im, [p], self.col["sea"], aa, 4)
            cv2.fillPoly(alpha, [p], 0, aa, 4)
        lines = [p for _, p in self.seen(self.state, scale)] if self.c["states"] else []
        cv2.polylines(im, lines, False, self.col["state"], max(1, round(u)), aa, 4)
        cv2.polylines(im, [p for _, p in shapes], True, self.col["border"], max(1, round(2 * u)), aa, 4)
        if self.c["transparent"]:
            cv2.polylines(alpha, [p for _, p in shapes], True, 255, max(1, round(2 * u)), aa, 4)
            return np.dstack([im, alpha])
        return im

    def frame(self, t):
        tm, u = self.c["timing"], self.unit
        self.mid, scale = self.camera(t)
        key = (scale, *self.mid)
        if getattr(self, "_key", None) != key:
            self._key, self._base = key, self.base_map(scale)
        im = self._base.copy()

        # How far along the line are we, and which stops have been reached?
        reached, travelled, flying = [self.begin[0] - 0.3], 0.0, False
        for n, begin in enumerate(self.begin):
            a, b = self.length[self.marks[n]], self.length[self.marks[n + 1]]
            if t > begin:
                travelled = a + (b - a) * ease((t - begin) / self.leg(n))
                flying = self.fly[n + 1] and t < begin + self.leg(n)
            reached.append(begin + self.leg(n) * 0.9)
        # The part of the route before a zoom_in fades out as the camera moves in on the next part.
        group = max([n for n, v in enumerate(self.views[1:]) if v[0] <= t] or [0])
        if group and t < self.views[group + 1][0] + tm["zoom"]:
            old = im.copy()
            self.draw_line(old, self.line[self.marks[self.cuts[group - 1]]:self.marks[self.cuts[group]] + 1], scale)
            k = ease((t - self.views[group + 1][0]) / tm["zoom"])
            im = cv2.addWeighted(old, 1 - k, im, k, 0)
        first = self.marks[self.cuts[group]]
        if travelled > self.length[first]:
            n = np.searchsorted(self.length, travelled)
            tip = [np.interp(travelled, self.length, self.line[:, j]) for j in (0, 1)]
            path = self.draw_line(im, np.vstack([self.line[first:n], tip]), scale)
            if flying:
                (x0, y0), (x, y) = path[max(0, len(path) - 4)] / 16, path[-1] / 16
                turn = math.atan2(y - y0, x - x0)
                turn = np.array([[math.cos(turn), math.sin(turn)], [-math.sin(turn), math.cos(turn)]])
                plane = np.round((PLANE * 30 * u @ turn + [x, y]) * 16).astype(np.int32)
                cv2.polylines(im, [plane], True, self.paint((10, 25, 32)), max(1, round(8 * u)), cv2.LINE_AA, 4)
                cv2.fillPoly(im, [plane], self.paint(self.col["text"]), cv2.LINE_AA, 4)
            elif travelled < self.length[-1] and travelled not in self.length[self.marks]:
                cv2.circle(im, tuple(int(v) for v in path[-1]), round(13 * u * 16), self.paint(self.col["text"]), -1, cv2.LINE_AA, 4)

        # Stops pop in with their names.
        pil = Image.fromarray(im)
        d = ImageDraw.Draw(pil)
        font = load_font(40 * u, self.c["font"])
        for stop_, at, repeat in zip(self.stops, reached, self.repeat):
            if repeat:
                continue
            pop = ease((t - at) / 0.35)
            if pop <= 0:
                continue
            x, y = self.pixels(mercator(stop_["at"]), scale)
            r = 13 * u * (pop + 0.35 * math.sin(math.pi * pop))
            d.ellipse((x - r, y - r, x + r, y + r), fill=self.paint(self.col["text"]), outline=self.paint(self.col["route"]), width=max(1, round(5 * u)))
            if pop > 0.5:
                gap = 28 * u
                dx, dy, anchor = {"right": (gap, 0, "lm"), "left": (-gap, 0, "rm"), "up": (0, -gap, "mb"),
                                  "down": (0, gap, "mt")}[stop_.get("label", "right")]
                d.text((x + dx, y + dy), stop_["name"], font=font, anchor=anchor, fill=self.paint(self.col["text"]),
                       stroke_width=max(1, round(4 * u)), stroke_fill=self.paint((10, 25, 32)))
        return np.array(pil)

    def draw_line(self, im, points, scale):
        path = np.round(self.pixels(points, scale) * 16).astype(np.int32)
        for colour, wide in (((10, 25, 32), 13), (self.col["route"], 7)):
            cv2.polylines(im, [path], False, self.paint(colour), max(1, round(wide * self.unit)), cv2.LINE_AA, 4)
        return path

    def paint(self, colour):
        return tuple(colour) + ((255,) if self.c["transparent"] else ())


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("trip", type=Path)
    p.add_argument("-o", "--output", type=Path, required=True)
    p.add_argument("--still", type=float, help="save one frame at this second as a PNG")
    p.add_argument("--overwrite", action="store_true")
    a = p.parse_args()
    if not a.trip.is_file():
        stop(f"trip file not found: {a.trip}")
    m = Map(json.loads(a.trip.read_text(encoding="utf-8")), a.trip.resolve().parent)
    out = new_file(a.output, a.overwrite)
    if a.still is not None:
        Image.fromarray(m.frame(a.still)).save(out)
    else:
        total, fps = round(m.seconds * m.c["fps"]), m.c["fps"]
        video = VideoWriter(out, m.w, m.h, fps, m.c["transparent"])
        for n in range(total):
            video.write(m.frame(n / fps))
        video.close()
    print(f"Saved: {out}" + ("" if a.still is not None else f" ({m.seconds:.2f} s)"))


if __name__ == "__main__":
    main()
