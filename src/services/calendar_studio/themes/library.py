"""Featured Volume: six small books and a central weekday volume."""
from .base import DateRenderer, GOLD
from .celestial import alpha

from .palette import MONTH_COLORS
# Indexed by Monday-first week_day; Roman numbering starts on Sunday.
ROMAN = ('II', 'III', 'IV', 'V', 'VI', 'VII', 'I')


class LibraryRenderer(DateRenderer):
    def render_surface(self, surface, date, x, y, size):
        if date.is_valid_date and size > 0:
            self.draw(surface, date, x, y, size)

    def draw(self, canvas, date, x, y, size):
        color = GOLD if date.is_birthday else MONTH_COLORS[date.month-1]
        s = size / 106

        def pts(points):
            return [(x+u*s, y+(v-45)*s) for u, v in points]

        def rect(a, b, w, h):
            return pts([(a, b), (a+w, b), (a+w, b+h), (a, b+h)])

        def fill(a, b, w, h, ink, outline=None, width=.55):
            canvas.filled_polygon(rect(a, b, w, h), ink,
                                  outline or ink, max(.5, width*s))

        def label(value, a, b, font, ink):
            px, py = pts([(a, b)])[0]
            canvas.text(value, px, py, font*s, ink)
        # Six distinct weekday volumes, with the selected one featured in front.
        others = [i for i in range(7) if i != date.week_day]
        for j, weekday in enumerate(others):
            a = -44+j*11+(22 if j >= 3 else 0)
            h = 30+(date.day*7+j*13) % 19
            b = 82-h
            fill(a, b, 9, h, alpha(color, .45 if date.is_birthday else .18), color)
            for v in (b+4, b+7, 77):
                fill(a+2, v, 5, .65, alpha(color, .75))
        # Glow, cover, inset panel, decorative spine and bookmark.
        for width, opacity in ((9, .035), (5, .065), (2, .14)):
            canvas.polygon(rect(-18, 4, 36, 78),
                           alpha(color, opacity), width*s)
        fill(-18, 4, 36, 78, alpha(color, .48 if date.is_birthday else .32), color, .9)
        fill(-14, 8, 28, 70, '#1C1922', color, .5)
        for v in (14, 17, 70, 73):
            fill(-10, v, 20, .6, color)
        canvas.filled_polygon(
            pts([(7, 4), (13, 4), (13, 24), (10, 21), (7, 24)]), color, color, max(.5, s*.5))
        label(ROMAN[date.week_day], 0, 29, 7, color)
        label(date.day, 0, 49, 25, '#FFE2A0' if date.is_birthday else '#F5EFF8')
        canvas.polygon(
            pts([(0, 60), (3, 63), (0, 66), (-3, 63)]), color, max(.5, s*.65))
        fill(-47, 84, 94, 1.5, color)
