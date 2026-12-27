import flet as ft
import flet.canvas as cv


@ft.control
class ContentLayout(ft.Container):
    def init(self):
        super().init()
        self.main_layout = ft.Column()
        self.week_name_layout = ft.Row()


@ft.control
class CalendarTitleLayout(ft.Container):
    month: str = ""
    year: str = ""

    def init(self):
        super().init()
        text = f"{self.month} {self.year}"
        self.txt_title = ft.Text(value=text)
        self.content = self.txt_title
        self.alignment = ft.Alignment.CENTER

    def update_title(self, year: str | None = None, month: str | None = None):
        if year:
            self.year = year
        if month:
            self.month = month
        text = f"{self.month} {self.year}"
        self.txt_title.value = text


@ft.control
class CalendarLayout(ft.Container):

    def init(self):
        super().init()
        self.main_layout = ft.Column(expand=True)
        self.title_layout = CalendarTitleLayout(expand=1)
        self.content_layout = ContentLayout(expand=7)
        self.main_layout.controls = [self.title_layout, self.content_layout]
        self.content = self.main_layout
