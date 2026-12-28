"""Seven-petal calendar: Monday at twelve o'clock, clockwise to Sunday."""
import math
from .base import DateRenderer, GOLD

from .palette import MONTH_COLORS


def mix(color, target, amount):
    a, b = (tuple(bytes.fromhex(c[1:])) for c in (color, target))
    return '#' + ''.join(f'{round(x+(y-x)*amount):02X}' for x, y in zip(a, b))


def cubic(a, b, c, d, t):
    u = 1-t
    return tuple(u**3*a[i]+3*u*u*t*b[i]+3*u*t*t*c[i]+t**3*d[i] for i in range(2))


def petal_points(x, y, size, weekday):
    """Sample a rounded Bézier petal; shared by screen and PNG export."""
    segments = (
        ((-.075, -.16), (-.205, -.29), (-.14, -.46), (0, -.46)),
        ((0, -.46), (.14, -.46), (.205, -.29), (.075, -.16)),
    )
    angle = weekday * math.tau / 7
    co, si = math.cos(angle), math.sin(angle)
    return [(x+size*(u*co-v*si), y+size*(u*si+v*co))
            for segment in segments for k in range(33)
            for u, v in [cubic(*segment, k/32)]]


class BotanicalRenderer(DateRenderer):
    def render_surface(self, surface, date, x, y, size):
        # Botanical owns its birthday palette; no generic gold ring or gold text.
        if date.is_valid_date and size > 0:
            self.draw(surface, date, x, y, size)

    def draw(self, canvas, date, x, y, size):
        if date.is_birthday:
            base, active, inactive, outline = '#B58A35', GOLD, '#F3E0A3', '#B58A35'
        else:
            active = outline = MONTH_COLORS[date.month-1]
            inactive = '#40' + active[1:]
            base = active
        for weekday in [i for i in range(7) if i != date.week_day] + [date.week_day]:
            canvas.filled_polygon(petal_points(x, y, size, weekday),
                                  active if weekday == date.week_day else inactive,
                                  outline, max(1, size*.006))
        canvas.disk(x, y, size*.19, base)
        self.text(canvas, date.day, x, y, size*.19, '#FFFFFF')
