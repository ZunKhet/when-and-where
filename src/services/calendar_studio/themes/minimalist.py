"""Minimalist orbit: one dot, seven possible weekday positions."""
import math
from .base import DateRenderer, FOREGROUND, GOLD

from .palette import MONTH_COLORS

class MinimalistRenderer(DateRenderer):
    def render_surface(self, surface, date, x, y, size):
        # Avoid the generic birthday wrapper: this theme owns its gold styling.
        if date.is_valid_date and size > 0:
            self.draw(surface, date, x, y, size)

    def draw(self, canvas, date, x, y, size):
        accent = GOLD if date.is_birthday else MONTH_COLORS[(date.palette_month or date.month)-1]
        radius = size * .35
        angle = math.tau * date.week_day / 7
        ring_color = GOLD if date.is_birthday else '#80' + accent[1:]
        canvas.ring(x, y, radius, ring_color, max(1, size * .009))
        canvas.disk(x + radius * math.sin(angle),
                    y - radius * math.cos(angle), size * .05, accent)
        self.text(canvas, date.day, x, y, size * .28,
                  GOLD if date.is_birthday else FOREGROUND)
