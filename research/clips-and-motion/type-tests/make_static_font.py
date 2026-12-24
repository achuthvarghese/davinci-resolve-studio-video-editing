"""Turn one weight of a variable font into a static font with its own family name.
libass 0.17.1 ignores variable weights, so do this before using them in ASS.
Usage: python3 make_static_font.py IN.ttf OUT.ttf "Family Name" wght=800 [wdth=100]
Rename the family (as here): some OFL fonts reserve their name for unmodified files."""
import sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
src, out, name, *axes = sys.argv[1:]
f = instancer.instantiateVariableFont(TTFont(src), {k: float(v) for k, v in (a.split('=') for a in axes)})
for r in f['name'].names:
    if r.nameID in (1, 4, 16): r.string = name
    elif r.nameID == 6: r.string = name.replace(' ', '') + '-Regular'
    elif r.nameID in (2, 17): r.string = 'Regular'
f.save(out); o = f['OS/2']
print(name, '| ASS Fontsize = wanted em px /', round(f['head'].unitsPerEm / (o.usWinAscent + o.usWinDescent), 2))
