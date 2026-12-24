#!/usr/bin/env python3
"""Fetch OFL fonts from the Fontsource npm packages and convert them to TTF for libass.

Usage: python3 fetch_fonts.py OUT_DIR family-slug [family-slug ...] [--subset latin]
Example: python3 fetch_fonts.py fonts/ttf inter anton instrument-serif --subset latin

Why npm: the npm registry is reachable from locked-down servers where Google Fonts may not be.
Each package's license is read from npm and printed; anything other than OFL-1.1 is skipped.
Needs: npm, fontTools (pip install fonttools). WOFF (zlib) is converted; WOFF2 would need brotli.
Note: Fontsource splits fonts per unicode subset. English needs 'latin'; Hindi later needs
'devanagari', Malayalam needs 'malayalam' (check each family offers that subset).
"""
import glob, json, os, subprocess, sys, tarfile, tempfile
from fontTools.ttLib import TTFont

args = sys.argv[1:]
subset = 'latin'
if '--subset' in args:
    i = args.index('--subset'); subset = args[i + 1]; del args[i:i + 2]
out, families = args[0], args[1:]
os.makedirs(out, exist_ok=True)
for fam in families:
    pkg = f'@fontsource/{fam}'
    lic = subprocess.run(['npm', 'view', pkg, 'license', '--json'], capture_output=True, text=True).stdout.strip()
    lic = json.loads(lic) if lic else None
    if lic != 'OFL-1.1':
        print(f'SKIP {fam}: license {lic!r} is not OFL-1.1'); continue
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(['npm', 'pack', pkg, '--pack-destination', td], capture_output=True, check=True)
        tgz = glob.glob(os.path.join(td, '*.tgz'))[0]
        with tarfile.open(tgz) as t:
            t.extractall(td, filter='data')
        files = sorted(glob.glob(os.path.join(td, 'package', 'files', f'{fam}-{subset}-*.woff')))
        names = set()
        for f in files:
            font = TTFont(f); font.flavor = None
            dst = os.path.join(out, os.path.basename(f).replace('.woff', '.ttf'))
            font.save(dst)
            names.add(f"{font['name'].getDebugName(1)} / {font['name'].getDebugName(2)}")
        # Each weight is its own family in these files (e.g. 'Inter Black'), so the ASS
        # Fontname must be that exact family name; italics are picked with the Italic flag.
        print(f'OK {fam}: {len(files)} files, license OFL-1.1, ASS family / style names:')
        for n in sorted(names):
            print('   ', n)
