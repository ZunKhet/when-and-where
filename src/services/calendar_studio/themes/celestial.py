"""Seven luminous stars, Monday at twelve o'clock, clockwise to Sunday."""
import math
from .base import DateRenderer, GOLD

from .palette import MONTH_COLORS
BASE_COLOR = '#10121C'


def alpha(color, opacity):
    return f'#{round(255 * opacity):02X}{color[1:]}'


def star_positions(x, y, size):
    return [(x + size*.335*math.sin(i*math.tau/7),
             y - size*.335*math.cos(i*math.tau/7)) for i in range(7)]


def glow(canvas, x, y, radius, color, strength):
    # Nested alpha disks approximate a radial halo on both drawing backends.
    for i in range(10, 0, -1):
        t = i/10
        canvas.disk(x, y, radius*t, alpha(color, strength*(.018+.12*(1-t)**2)))


def star_points(x, y, radius):
    return [(x + r*math.cos(a), y + r*math.sin(a))
            for i in range(8)
            for a in [i*math.pi/4-math.pi/2]
            for r in [radius if i % 2 == 0 else radius*.16]]


class CelestialRenderer(DateRenderer):
    def render_surface(self, surface, date, x, y, size):
        if date.is_valid_date and size > 0:
            self.draw(surface, date, x, y, size)

    def draw(self, canvas, date, x, y, size):
        color = GOLD if date.is_birthday else MONTH_COLORS[date.month-1]
        points = star_positions(x, y, size)
        connections = [points[(2*i) % 7] for i in range(7)]
        for width, opacity in ((.035, .045), (.019, .09), (.006, .65)):
            canvas.polygon(connections, alpha(
                color, opacity), max(1, size*width))
        for i, (sx, sy) in enumerate(points):
            active = i == date.week_day
            glow(canvas, sx, sy, size*(.15 if active else .07),
                 color, 1 if active else .38)
            radius = size*(.092 if active else .043)
            fill = '#FFFFFF' if active else alpha(color, .55)
            canvas.filled_polygon(star_points(sx, sy, radius), fill,
                                  color if active else alpha(color, .55), max(.5, size*.003))
            canvas.disk(sx, sy, size*(.018 if active else .009),
                        color if active else alpha(color, .65))
            if active:
                canvas.disk(sx, sy, size*.012, '#FFFFFF')
        glow(canvas, x, y, size*.26, color, .65)
        canvas.disk(x, y, size*.18, BASE_COLOR)
        canvas.ring(x, y, size*.18, color, max(1, size*.008))
        self.text(canvas, date.day, x, y, size*.19, '#FFFFFF')
