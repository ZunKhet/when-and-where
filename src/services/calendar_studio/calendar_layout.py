from utils.time_util import CALENDAR_ENGINE, make_date_info, DateInfo
import flet as ft
import flet.canvas as cv
from .themes import CalendarTheme
from .themes.registry import RENDERERS
from .themes.headers import header_png, HEADER_RATIO

CELL_SIZE = 150
GAP = 6
GRID_WIDTH = 7*CELL_SIZE + 6*GAP


@ft.control
class DateLayout(ft.Container):
    date_info: DateInfo | None = None
    theme: CalendarTheme = CalendarTheme.BOTANICAL

    def init(self):
        super().init()
        self.width = CELL_SIZE
        self.height = CELL_SIZE
        self.canvas = cv.Canvas(width=CELL_SIZE, height=CELL_SIZE)
        self.content = self.canvas
        self.redraw()

    def redraw(self):
        if self.date_info is not None:
            RENDERERS[self.theme].render(
                self.canvas, self.date_info, CELL_SIZE, CELL_SIZE)

    def set_theme(self, theme):
        self.theme = theme
        self.redraw()


@ft.control
class AllDatesLayout(ft.Column):
    def update_weeks(self, year, month, theme=CalendarTheme.BOTANICAL, birthday=None, palette_month=None):
        self.spacing = GAP
        self.controls = [ft.Row(spacing=GAP, controls=[
            DateLayout(date_info=make_date_info(
                year, month, day, birthday, palette_month), theme=theme)
            for day in week]) for week in CALENDAR_ENGINE.get_month(year, month)]

    def set_theme(self, theme):
        for row in self.controls:
            for cell in row.controls:
                cell.set_theme(theme)


@ft.control
class CalendarLayout(ft.Container):
    def init(self):
        super().init()
        self.header = ft.Image(src="", width=GRID_WIDTH,
                               height=round(GRID_WIDTH*HEADER_RATIO))
        self.all_dates_layout = AllDatesLayout()
        grid = ft.Column(width=GRID_WIDTH, spacing=GAP, controls=[
                         self.header, self.all_dates_layout])
        self.content = ft.Column(horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                 controls=[ft.Container(width=GRID_WIDTH, content=ft.Row(
                                     scroll=ft.ScrollMode.AUTO, controls=[grid]))])

    def update_header(self, year, month, theme, palette_month=None):
        self.header.src = header_png(
            year, month, theme, GRID_WIDTH, CELL_SIZE, GAP, palette_month=palette_month)
