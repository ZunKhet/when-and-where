from datetime import date, datetime
import flet as ft
from utils.time_util import MONTH_NAME_MAP, picker_calendar_date
from .themes import CalendarTheme
from .selector_layout import SelectorLayout, SelectorLayoutController
from .calendar_layout import CalendarLayout


@ft.control
class CalendarStudioLayout(ft.Column):
    def init(self):
        super().init()
        self.selector_layout = SelectorLayout()
        self.selector_layout_controller = SelectorLayoutController(
            self.selector_layout)
        self.calender_layout = CalendarLayout()
        self.birthday_button = ft.Button('Select birthday', icon=ft.Icons.CAKE)
        self.clear_button = ft.Button('Clear birthday', disabled=True)
        self.month_download = ft.Button(
            'Download month PNG', icon=ft.Icons.DOWNLOAD)
        self.year_download = ft.Button(
            'Download year PNG', icon=ft.Icons.DOWNLOAD)
        self.status = ft.Text('')
        self.controls = [ft.Row(wrap=True, controls=[self.birthday_button, self.clear_button]),
                         self.selector_layout, ft.Row(
                             wrap=True, controls=[self.month_download, self.year_download]),
                         self.status, self.calender_layout]


class CalendarStudioLayoutController:
    def __init__(self, calendar_studio_layout):
        self.layout = calendar_studio_layout
        self.birthday = None
        selector = self.layout.selector_layout
        selector.year_dropdown.on_select = self.handle_date_selection
        selector.month_dropdown.on_select = self.handle_date_selection
        selector.theme_dropdown.on_select = self.handle_theme_selection
        self.layout.birthday_button.on_click = self.open_birthday
        self.layout.clear_button.on_click = self.clear_birthday
        self.layout.month_download.on_click = self.download_month
        self.layout.year_download.on_click = self.download_year
        self.refresh_calendar()

    def selection(self):
        s = self.layout.selector_layout
        return int(s.year_dropdown.value), int(s.month_dropdown.value), CalendarTheme(s.theme_dropdown.value)

    def refresh_calendar(self):
        year, month, theme = self.selection()
        cal = self.layout.calender_layout
        cal.update_header(year, month, theme)
        cal.all_dates_layout.update_weeks(year, month, theme, self.birthday)

    def handle_date_selection(self, e):
        self.refresh_calendar()
        self.layout.update()

    def handle_theme_selection(self, e):
        self.refresh_calendar()
        self.layout.update()

    def open_birthday(self, e):
        picker = ft.DatePicker(first_date=datetime(1900, 1, 1), last_date=datetime.combine(date.today(), datetime.min.time()),
                               value=datetime.combine(
                                   self.birthday, datetime.min.time()) if self.birthday else None,
                               on_change=self.birthday_changed)
        self.layout.page.show_dialog(picker)

    def birthday_changed(self, e):
        value = e.control.value
        if value is not None:
            self.birthday = picker_calendar_date(value)
            self.layout.birthday_button.content = f'Birthday: {self.birthday:%d %b %Y}'
            self.layout.clear_button.disabled = False
            self.refresh_calendar()
            self.layout.update()

    def clear_birthday(self, e):
        self.birthday = None
        self.layout.birthday_button.content = 'Select birthday'
        self.layout.clear_button.disabled = True
        self.refresh_calendar()
        self.layout.update()

    async def download_month(self, e):
        await self.download(False)

    async def download_year(self, e):
        await self.download(True)

    async def download(self, annual):
        year, month, theme = self.selection()
        birthday = self.birthday
        self.layout.month_download.disabled = self.layout.year_download.disabled = True
        self.layout.status.value = 'Generating PNG…'
        self.layout.update()
        try:
            from .exporter import export_png
            data = export_png(year, None if annual else month, theme, birthday)
            filename = f'calendar-{year}{"" if annual else f"-{month:02d}"}-{
                theme.value}.png'
            picker = ft.FilePicker()
            path = await picker.save_file(file_name=filename, src_bytes=data,
                                          file_type=ft.FilePickerFileType.CUSTOM, allowed_extensions=['png'])
            if path and not self.layout.page.web:
                from pathlib import Path
                Path(path).write_bytes(data)
            self.layout.status.value = 'PNG download requested.' if self.layout.page.web else (
                'PNG saved.' if path else 'Save cancelled.')
        except Exception as exc:
            self.layout.status.value = f'PNG export failed: {exc}'
        finally:
            self.layout.month_download.disabled = self.layout.year_download.disabled = False
            self.layout.update()
