"""Sevenfold Paradox: luminous, interlocking pseudo-3D beams."""
import math
from .base import DateRenderer, GOLD, FOREGROUND
from .celestial import alpha

from .palette import MONTH_COLORS

# Local coordinates from the confirmed design, scaled to fit each cell.
FACE = [(-40, -101), (40, -101), (27, -70), (-15, -70), (-15, -45), (-40, -58)]
SIDES = [([(40, -101), (49, -92), (36, -61), (27, -70)], .32),
         ([(-15, -70), (27, -70), (36, -61), (-6, -61)], .65),
         ([(-15, -70), (-6, -61), (-6, -36), (-15, -45)], .38)]


def transform(points, x, y, size, weekday):
    a = weekday * math.tau / 7
    s = size / 260
    return [(x+s*(u*math.cos(a)-v*math.sin(a)),
             y+s*(u*math.sin(a)+v*math.cos(a))) for u, v in points]


class GeometricRenderer(DateRenderer):
    def render_surface(self, surface, date, x, y, size):
        if date.is_valid_date and size > 0:
            self.draw(surface, date, x, y, size)

    def draw(self, canvas, date, x, y, size):
        color = GOLD if date.is_birthday else MONTH_COLORS[date.month-1]
        order = [i for i in range(7) if i != date.week_day] + [date.week_day]

        def pts(points, i):
            return transform(points, x, y, size, i)
        # Draw halos first so neighboring faces remain crisp.
        for i in order:
            if i == date.week_day or date.is_birthday:
                strength = 1 if i == date.week_day else .55
                for width, opacity in ((.05, .035), (.032, .07), (.017, .15)):
                    canvas.polygon(pts(FACE, i), alpha(
                        color, opacity*strength), max(1, size*width))
        for i in order:
            active = i == date.week_day
            lit = active or date.is_birthday
            for side, brightness in SIDES:
                canvas.filled_polygon(pts(side, i), alpha(color, brightness if active else brightness*.65 if lit else .09),
                                      alpha(color, .8 if lit else .38), max(.6, size*.003))
            canvas.filled_polygon(pts(FACE, i), alpha(color, .68 if active else .36 if lit else .08),
                                  color if lit else alpha(color, .5), max(.7, size*(.007 if active else .003)))
            # Thin bright bevels, represented as narrow polygons on both backends.
            edge = [(-34, -96), (33, -96), (23, -75),
                    (21, -75), (30, -94), (-34, -94)]
            highlight = '#FFFFFF' if active else alpha(
                color, .75 if lit else .28)
            canvas.filled_polygon(pts(edge, i), highlight,
                                  highlight, max(.5, size*.002))
            for u, v, length in [(-29, -88, 24), (1, -88, 10), (-29, -83, 13)]:
                mark = [(u, v), (u+length, v), (u+length, v+1), (u, v+1)]
                ink = color if active else alpha(color, .65 if lit else .25)
                canvas.filled_polygon(
                    pts(mark, i), ink, ink, max(.5, size*.002))
        self.text(canvas, date.day, x, y, size*.20, FOREGROUND)
