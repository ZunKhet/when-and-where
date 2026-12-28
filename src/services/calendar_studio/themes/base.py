from abc import ABC, abstractmethod

GOLD = "#FFD166"
FOREGROUND = "#F5F3FF"


class FletSurface:
    def __init__(self, canvas):
        self.canvas = canvas

    def text(self, value, x, y, size, color):
        import flet as ft
        import flet.canvas as cv
        self.canvas.shapes.append(cv.Text(x=x, y=y, value=str(value),
                                          alignment=ft.Alignment.CENTER, style=ft.TextStyle(size=size, color=color)))

    def ring(self, x, y, radius, color, width):
        import flet as ft
        import flet.canvas as cv
        self.canvas.shapes.append(cv.Circle(x=x, y=y, radius=radius,
                                            paint=ft.Paint(color=color, style=ft.PaintingStyle.STROKE, stroke_width=width)))

    def polygon(self, points, color, width):
        import flet as ft
        import flet.canvas as cv
        elements = [cv.Path.MoveTo(*points[0])] + [cv.Path.LineTo(*p)
                                                   for p in points[1:]] + [cv.Path.Close()]
        self.canvas.shapes.append(cv.Path(elements=elements, paint=ft.Paint(
            color=color, style=ft.PaintingStyle.STROKE, stroke_width=width)))

    def filled_polygon(self, points, fill, outline, width=1):
        import flet as ft
        import flet.canvas as cv
        elements = [cv.Path.MoveTo(*points[0])] + [cv.Path.LineTo(*p)
                                                   for p in points[1:]] + [cv.Path.Close()]
        self.canvas.shapes.append(cv.Path(elements=elements, paint=ft.Paint(
            color=fill, style=ft.PaintingStyle.FILL)))
        self.polygon(points, outline, width)

    def disk(self, x, y, radius, color):
        import flet as ft
        import flet.canvas as cv
        self.canvas.shapes.append(cv.Circle(x=x, y=y, radius=radius, paint=ft.Paint(
            color=color, style=ft.PaintingStyle.FILL)))


class GoldSurface:
    def __init__(self, surface):
        self.surface = surface

    def text(self, value, x, y, size, color):
        self.surface.text(value, x, y, size, GOLD)

    def ring(self, x, y, radius, color, width):
        self.surface.ring(x, y, radius, GOLD, width)

    def polygon(self, points, color, width):
        self.surface.polygon(points, GOLD, width)


class DateRenderer(ABC):
    def render(self, canvas, date, width, height):
        canvas.shapes.clear()
        self.render_surface(FletSurface(canvas), date,
                            width/2, height/2, min(width, height))

    def render_surface(self, surface, date, x, y, size):
        if not date.is_valid_date or size <= 0:
            return
        if date.is_birthday:
            surface = GoldSurface(surface)
            surface.ring(x, y, size*.46, GOLD, max(1, size*.009))
        self.draw(surface, date, x, y, size)

    @abstractmethod
    def draw(self, canvas, date, x, y, size):
        pass

    @staticmethod
    def text(canvas, value, x, y, size, color=FOREGROUND):
        canvas.text(value, x, y, size, color)

    @staticmethod
    def ring(canvas, x, y, radius, color, width=1):
        canvas.ring(x, y, radius, color, width)
