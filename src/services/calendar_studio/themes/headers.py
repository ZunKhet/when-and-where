"""Shared header artwork for the web calendar and PNG exports."""
from pathlib import Path
from io import BytesIO
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
from utils.time_util import MONTH_NAME_MAP
from .palette import MONTH_COLORS

HEADER_RATIO = 155 / 700
FONT_DIR = Path(__file__).resolve().parent / 'header_fonts'
# Optional exact fonts can be installed with tools/install_header_fonts.py.
STYLES = {
    'botanical': ('CormorantGaramond-Italic.ttf', 'NotoSerifDisplay-Italic.ttf', False, 49, 0, ''),
    'celestial': ('Cinzel.ttf', 'NotoSerifDisplay-Regular.ttf', True, 38, 9, ''),
    'geometric': ('SpaceGrotesk.ttf', 'Lato-Semibold.ttf', True, 42, 6, ''),
    'library': ('PlayfairDisplay.ttf', 'NotoSerifDisplay-Regular.ttf', False, 46, 0, 'THE CHRONICLE OF TIME'),
    'cybernetic': ('Orbitron.ttf', 'DejaVuSansMono.ttf', True, 36, 4, 'CHRONO PROCESSING SYSTEM'),
    'minimalist': ('Raleway.ttf', 'Lato-Light.ttf', False, 46, 2, ''),
}


@lru_cache(maxsize=128)
def font(theme, size):
    filename, fallback, *_ = STYLES[theme]
    for path in (FONT_DIR / filename, fallback):
        try:
            f = ImageFont.truetype(str(path), size)
            if path == FONT_DIR / filename:
                try:
                    axes = f.get_variation_axes()
                    weight = {'geometric': 600, 'cybernetic': 600,
                              'minimalist': 300}.get(theme, 400)
                    f.set_variation_by_axes([max(a['minimum'], min(
                        a['maximum'], weight)) if a['name'] == b'Weight' else a['default'] for a in axes])
                except (OSError, AttributeError):
                    pass
            return f
        except OSError:
            pass
    return ImageFont.load_default(size=size)


def render_header(year, month, theme, width, cell, gap, pad=0):
    theme = str(theme)
    _, _, upper, title_size, tracking, subtitle = STYLES[theme]
    grid_width = 7*cell + 6*gap
    scale = grid_width / 700
    height = round(155*scale)
    image = Image.new('RGBA', (round(width), height))
    d = ImageDraw.Draw(image)
    color = MONTH_COLORS[month-1]
    rgb = tuple(bytes.fromhex(color[1:]))
    def point(x, y): return (pad+x*scale, y*scale)

    def line(points, opacity=150, weight=1):
        d.line([point(*p) for p in points], fill=(*rgb, opacity),
               width=max(1, round(weight*scale)), joint='curve')

    def poly(points, opacity=200):
        d.polygon([point(*p) for p in points], fill=(*rgb, opacity))

    def text(value, x, y, size, spacing=0, fill=color):
        f = font(theme, max(1, round(size*scale)))
        lengths = [d.textlength(ch, font=f) for ch in value]
        spacing *= scale
        total = sum(lengths)+spacing*(len(value)-1)
        px, py = point(x, y)
        if not spacing:
            d.text((px, py), value, font=f, fill=fill, anchor='mm')
        else:
            px -= total/2
            for ch, length in zip(value, lengths):
                d.text((px, py), ch, font=f, fill=fill, anchor='lm')
                px += length+spacing
    name = MONTH_NAME_MAP[month]
    if subtitle:
        text(subtitle, 350, 19, 10, 3)
    text(name.upper() if upper else name, 350, 55, title_size, tracking)
    text(str(year), 350, 91, 17, 5, '#D3D3D3')
    if theme == 'celestial':
        for x in (65, 635):
            for r in (19, 13, 8):
                d.ellipse([point(x-r, 48-r), point(x+r, 48+r)],
                          fill=(*rgb, 22))
            poly([(x, 32), (x+2, 46), (x+16, 48), (x+2, 50),
                 (x, 64), (x-2, 50), (x-16, 48), (x-2, 46)])
        line([(50, 107), (335, 107)])
        line([(365, 107), (650, 107)])
        poly([(350, 101), (354, 107), (350, 113), (346, 107)])
    elif theme == 'minimalist':
        line([(325, 108), (375, 108)], 180, 1.5)
    else:
        for sign in (-1, 1):
            origin = 350+sign*(95 if theme == 'botanical' else 65)
            def mirror(points): return [(origin+sign*x, y) for x, y in points]
            if theme == 'botanical':
                line(
                    mirror([(0, 91), (35, 96), (75, 96), (110, 91), (145, 83)]))
                for j in range(5):
                    x = 18+j*25
                    y = 95-(j-1)**2*.65
                    poly(
                        mirror([(x, y), (x+3, y-12), (x+14, y-19), (x+12, y-7)]), 130)
                    poly(
                        mirror([(x, y), (x+10, y+9), (x+22, y+6), (x+12, y+1)]), 85)
            elif theme == 'geometric':
                line(mirror([(0, 91), (80, 91), (95, 76),
                     (225, 76), (240, 91), (270, 91)]))
                line(mirror([(80, 98), (95, 83), (225, 83)]), 100)
                poly(mirror([(270, 86), (275, 91), (270, 96), (265, 91)]))
            elif theme == 'library':
                line(mirror([(0, 99), (225, 99)]))
                line(mirror([(15, 104), (210, 104)]), 90)
                poly(mirror([(107, 99), (112, 94), (117, 99), (112, 104)]))
                line(
                    mirror([(225, 99), (238, 87), (248, 89), (246, 97), (235, 99)]))
            elif theme == 'cybernetic':
                line(mirror([(0, 91), (40, 91), (52, 79), (130, 79),
                     (145, 94), (240, 94), (240, 69), (265, 69)]))
                line(mirror([(52, 79), (52, 61), (100, 61)]))
                poly(mirror([(262, 66), (268, 66), (268, 72), (262, 72)]))
    for col, label in enumerate(('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')):
        x = (cell/2+col*(cell+gap))/scale
        text(label.upper() if theme not in ('botanical', 'library') else label, x, 135, 17 if theme in (
            'botanical', 'library') else 14, 0 if theme in ('botanical', 'library') else 2)
        if theme == 'cybernetic':
            line([(x-16, 146), (x+16, 146)], 110)
    return image


def header_png(*args, **kwargs):
    output = BytesIO()
    render_header(*args, **kwargs).save(output, format='PNG')
    return output.getvalue()
