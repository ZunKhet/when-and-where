"""Central Processor: seven powered circuit paths, Monday at the top."""
import math
from .base import DateRenderer, GOLD
from .celestial import alpha

from .palette import MONTH_COLORS
MAIN = [(0, -43), (0, -65), (-18, -83), (-18, -112), (0, -112), (0, -125)]
BRANCH = [(0, -65), (24, -90), (24, -106)]


class CyberneticRenderer(DateRenderer):
    def render_surface(self, surface, date, x, y, size):
        if date.is_valid_date and size > 0:
            self.draw(surface, date, x, y, size)

    def draw(self, canvas, date, x, y, size):
        color = GOLD if date.is_birthday else MONTH_COLORS[date.month-1]
        s = size / 280

        def points(p, i=0):
            a = i*math.tau/7
            return [(x+s*(u*math.cos(a)-v*math.sin(a)), y+s*(u*math.sin(a)+v*math.cos(a))) for u, v in p]

        def rect(u, v, w, h):
            return [(u, v), (u+w, v), (u+w, v+h), (u, v+h)]

        def fill(p, ink, i=0, outline=None):
            canvas.filled_polygon(
                points(p, i), ink, outline or ink, max(.3, s*.45))

        def trace(path, ink, width, i):
            # Open paths are built from segment quads using shared surface primitives.
            for (u, v), (a, b) in zip(path, path[1:]):
                length = math.hypot(a-u, b-v)
                nx, ny = -(b-v)*width/(2*length), (a-u)*width/(2*length)
                fill([(u+nx, v+ny), (a+nx, b+ny),
                     (a-nx, b-ny), (u-nx, v-ny)], ink, i)
        order = [i for i in range(7) if i != date.week_day]+[date.week_day]
        for i in order:
            active = i == date.week_day
            if active or date.is_birthday:
                for w, o in ((12, .035), (7, .07), (4, .14)):
                    for path in (MAIN, BRANCH):
                        trace(path, alpha(color, o*(1 if active else .5)), w, i)
        for i in order:
            active = i == date.week_day
            ink = color if active else alpha(
                color, .8 if date.is_birthday else .28)
            for path in (MAIN, BRANCH):
                trace(path, ink, 2.6 if active else 1.3, i)
                if active:
                    trace(path, '#FFFFFF', .7, i)
            fill(rect(-4, -129, 8, 8), ink, i)
            px, py = points([(24, -106)], i)[0]
            canvas.disk(px, py, 4*s, ink)
            if active:
                fill(rect(-2, -127, 4, 4), '#FFFFFF', i)
                canvas.disk(px, py, 1.5*s, '#FFFFFF')
        for w, o in ((12, .04), (6, .09)):
            canvas.polygon(points(rect(-44, -44, 88, 88)),
                           alpha(color, o), w*s)
        canvas.filled_polygon(points(rect(-44, -44, 88, 88)),
                              '#382D17' if date.is_birthday else '#101E29', color, 1.8*s)
        canvas.filled_polygon(points(rect(-37, -37, 74, 74)),
                              '#211B10' if date.is_birthday else '#0A131C', alpha(color, .65), .7*s)
        for j in range(5):
            p = -24+j*12
            for r in (rect(p, -44, 1, 5), rect(p, 39, 1, 5), rect(-44, p, 5, 1), rect(39, p, 5, 1)):
                fill(r, alpha(color, .65))
        # Seven-segment digits provide identical digital typography in both backends.
        segments = (((2, 0), (12, 0)), ((14, 2), (14, 12)), ((14, 16), (14, 26)), ((
            2, 28), (12, 28)), ((0, 16), (0, 26)), ((0, 2), (0, 12)), ((2, 14), (12, 14)))
        digits = ('012345', '12', '01643', '01236', '5612',
                  '05623', '056234', '012', '0123456', '012356')
        value = str(date.day)
        scale = 1.65
        start = -(len(value)*14+(len(value)-1)*7)*scale/2
        for k, digit in enumerate(value):
            for idx in digits[int(digit)]:
                path = [(start+k*21*scale+u*scale, (v-14)*scale)
                        for u, v in segments[int(idx)]]
                trace(path, '#FFE6A9' if date.is_birthday else '#E4FAFF', 3.2, 0)
