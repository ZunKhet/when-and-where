"""PNG export using the same theme geometry as the Flet canvas."""
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont
from utils.time_util import CALENDAR_ENGINE, MONTH_NAME_MAP, make_date_info
from .themes.registry import RENDERERS
from .themes.base import FOREGROUND

BACKGROUND = '#141620'
CELL = 180
GAP = 8
PAD = 30
from .themes.headers import render_header, HEADER_RATIO
HEADER = round((7*CELL + 6*GAP)*HEADER_RATIO)
MONTH_W = 7*CELL + 6*GAP + 2*PAD
MONTH_H = HEADER + 6*CELL + 5*GAP + PAD

def to_pillow_color(color):
    """Convert Flet #AARRGGBB to Pillow #RRGGBBAA."""
    if isinstance(color, str) and color.startswith('#') and len(color) == 9:
        return '#' + color[3:] + color[1:3]
    return color

class PillowSurface:
    def __init__(self, image):
        self.image = image
        self.draw = ImageDraw.Draw(image, "RGBA")
        self.fonts = {}
    def text(self, value, x, y, size, color):
        size = max(1, round(size))
        if size not in self.fonts:
            self.fonts[size] = ImageFont.load_default(size=size)
        self.draw.text((x,y), str(value), font=self.fonts[size], fill=to_pillow_color(color), anchor='mm')
    def ring(self, x, y, radius, color, width):
        self.draw.ellipse((x-radius,y-radius,x+radius,y+radius), outline=to_pillow_color(color), width=max(1,round(width)))
    def polygon(self, points, color, width):
        self.draw.line([*points,points[0]], fill=to_pillow_color(color), width=max(1,round(width)), joint='curve')

    def filled_polygon(self, points, fill, outline, width=1):
        self.draw.polygon(points, fill=to_pillow_color(fill))
        self.polygon(points, outline, width)
    def disk(self, x, y, radius, color):
        self.draw.ellipse((x-radius,y-radius,x+radius,y+radius), fill=to_pillow_color(color))

def draw_month(surface, year, month, theme, birthday, left=0, top=0, palette_month=None):
    header = render_header(year,month,theme,MONTH_W,CELL,GAP,PAD,palette_month=palette_month)
    surface.image.paste(header,(left,top),header)
    for row, week in enumerate(CALENDAR_ENGINE.get_month(year,month)):
        for col, day in enumerate(week):
            info = make_date_info(year,month,day,birthday,palette_month)
            RENDERERS[theme].render_surface(surface,info,left+PAD+CELL/2+col*(CELL+GAP),
                top+HEADER+CELL/2+row*(CELL+GAP),CELL)

def export_png(year, month, theme, birthday=None, palette_overrides=None):
    """month=None exports a 3-column by 4-row annual calendar."""
    palette_overrides = palette_overrides or {}
    if month is None:
        image = Image.new('RGB',(3*MONTH_W,4*MONTH_H+90),BACKGROUND)
        surface = PillowSurface(image)
        surface.text(str(year),image.width/2,45,56,FOREGROUND)
        for m in range(1,13):
            draw_month(surface,year,m,theme,birthday,(m-1)%3*MONTH_W,90+(m-1)//3*MONTH_H, palette_month=palette_overrides.get(m))
    else:
        image = Image.new('RGB',(MONTH_W,MONTH_H),BACKGROUND)
        draw_month(PillowSurface(image),year,month,theme,birthday,palette_month=palette_overrides.get(month))
    output = BytesIO()
    image.save(output,format='PNG')
    return output.getvalue()
