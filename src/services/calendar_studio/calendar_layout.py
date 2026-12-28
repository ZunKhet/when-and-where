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
    cell_size: int = CELL_SIZE

    def init(self):
        super().init()
        self.width = self.cell_size
        self.height = self.cell_size
        self.canvas = cv.Canvas(width=self.cell_size, height=self.cell_size)
        self.content = self.canvas
        self.redraw()

    def redraw(self):
        if self.date_info is not None:
            RENDERERS[self.theme].render(
                self.canvas, self.date_info, self.cell_size, self.cell_size)

    def set_theme(self, theme):
        self.theme = theme
        self.redraw()


@ft.control
class AllDatesLayout(ft.Column):
    def update_weeks(self, year, month, theme=CalendarTheme.BOTANICAL, birthday=None, palette_month=None, cell_size=CELL_SIZE, gap=GAP):
        self.spacing = gap
        self.controls = [ft.Row(spacing=gap, controls=[
            DateLayout(date_info=make_date_info(
                year, month, day, birthday, palette_month), theme=theme, cell_size=cell_size)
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
        self.cell_size = CELL_SIZE
        self.gap = GAP
        self.grid = ft.Column(width=GRID_WIDTH, spacing=GAP, controls=[
            self.header, self.all_dates_layout])
        self.content = ft.Column(horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                 controls=[self.grid])

    def resize_grid(self, available_width):
        self.gap = 3 if available_width < 600 else GAP
        self.cell_size = min(CELL_SIZE, max(1, int((available_width - 6*self.gap)/7)))
        width = 7*self.cell_size + 6*self.gap
        self.grid.width = width
        self.grid.spacing = self.gap
        self.header.width = width
        self.header.height = round(width*HEADER_RATIO)

    def update_header(self, year, month, theme, palette_month=None):
        # Keep header artwork at full resolution; scale only its display.
        self.header.src = header_png(
            year, month, theme, GRID_WIDTH, CELL_SIZE, GAP, palette_month=palette_month)
