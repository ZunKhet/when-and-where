from datetime import date, datetime
import flet as ft
from utils.time_util import MONTH_NAME_MAP, picker_calendar_date
from .themes import CalendarTheme
from .themes.palette import MONTH_COLORS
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
        self.month_preview = ft.Button(
            'Preview & Save month', icon=ft.Icons.IMAGE)
        self.year_preview = ft.Button(
            'Preview & Save year', icon=ft.Icons.IMAGE)
        self.palette_dropdown = ft.Dropdown(label="Theme Color", value="default", width=230,
                                            options=[ft.DropdownOption(key="default", text="Default month color")] + [
                                                ft.DropdownOption(
                                                    key=str(i), text=f"{MONTH_NAME_MAP[i]} — {MONTH_COLORS[i-1]}")
                                                for i in range(1, 13)])
        self.palette_swatch = ft.Container(
            width=30, height=30, border_radius=6)
        self.palette_reset = ft.Button("Reset color")
        self.status = ft.Text('')
        self.controls = [ft.Row(wrap=True, controls=[self.birthday_button, self.clear_button]),
                         self.selector_layout,
                         ft.Row(wrap=True, controls=[
                                self.palette_dropdown, self.palette_swatch, self.palette_reset]),
                         self.calender_layout,
                         ft.Row(wrap=True, controls=[self.month_preview, self.year_preview]),
                         self.status]


class CalendarStudioLayoutController:
    def __init__(self, calendar_studio_layout):
        self.layout = calendar_studio_layout
        self.birthday = None
        self.palette_overrides = {}
        self.layout.palette_dropdown.on_select = self.handle_palette_selection
        self.layout.palette_reset.on_click = self.reset_palette
        selector = self.layout.selector_layout
        selector.year_dropdown.on_select = self.handle_date_selection
        selector.month_dropdown.on_select = self.handle_date_selection
        selector.theme_dropdown.on_select = self.handle_theme_selection
        self.layout.birthday_button.on_click = self.open_birthday
        self.layout.clear_button.on_click = self.clear_birthday
        self.layout.month_preview.on_click = self.preview_month
        self.layout.year_preview.on_click = self.preview_year
        self.refresh_calendar()

    def resize(self, page_width):
        available = max(100, int(page_width or 390) - 40)
        selector = self.layout.selector_layout
        selector.wrap = True
        for dropdown in (selector.year_dropdown, selector.month_dropdown, selector.theme_dropdown):
            dropdown.expand = None
            dropdown.width = min(220, available) if available < 600 else min(
                240, (available-20)//3)
        self.layout.palette_dropdown.width = min(300, available)
        self.layout.calender_layout.resize_grid(available)
        self.refresh_calendar()

    def selection(self):
        s = self.layout.selector_layout
        return int(s.year_dropdown.value), int(s.month_dropdown.value), CalendarTheme(s.theme_dropdown.value)

    def refresh_calendar(self):
        year, month, theme = self.selection()
        cal = self.layout.calender_layout
        palette_month = self.palette_overrides.get(month)
        self.layout.palette_dropdown.value = str(
            palette_month) if palette_month else "default"
        self.layout.palette_swatch.bgcolor = MONTH_COLORS[(
            palette_month or month)-1]
        self.layout.palette_reset.disabled = palette_month is None
        cal.update_header(year, month, theme, palette_month)
        cal.all_dates_layout.update_weeks(
            year, month, theme, self.birthday, palette_month, cal.cell_size, cal.gap)

    def handle_palette_selection(self, e):
        _, month, _ = self.selection()
        value = self.layout.palette_dropdown.value
        if value == "default":
            self.palette_overrides.pop(month, None)
        else:
            self.palette_overrides[month] = int(value)
        self.refresh_calendar()
        self.layout.update()

    def reset_palette(self, e):
        _, month, _ = self.selection()
        self.palette_overrides.pop(month, None)
        self.refresh_calendar()
        self.layout.update()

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

    async def preview_month(self, e):
        await self.preview(False)

    async def preview_year(self, e):
        await self.preview(True)



    async def preview(self, annual):
        year, month, theme = self.selection()
        birthday = self.birthday
        buttons = [self.layout.month_preview, self.layout.year_preview]
        for button in buttons:
            button.disabled = True
        self.layout.status.value = 'Generating PNG…'
        self.layout.update()
        try:
            from .exporter import export_png
            from .browser_export import open_browser_export
            data = export_png(year, None if annual else month,
                              theme, birthday, dict(self.palette_overrides))
            filename = f'calendar-{year}{"" if annual else f"-{month:02d}"}-{
                theme.value}.png'
            if self.layout.page.web and open_browser_export(data, filename):
                self.layout.status.value = 'Image preview opened.'
                return

            async def save(e):
                try:
                    path = await ft.FilePicker().save_file(file_name=filename, src_bytes=data,
                                                           file_type=ft.FilePickerFileType.CUSTOM, allowed_extensions=['png'])
                    if path and not self.layout.page.web:
                        from pathlib import Path
                        Path(path).write_bytes(data)
                    self.layout.status.value = 'Save requested.'
                except Exception as exc:
                    self.layout.status.value = f'Save failed: {exc}'
                self.layout.update()

            page = self.layout.page
            dialog = ft.AlertDialog(title=ft.Text('Preview & Save Image'),
                                    content=ft.Column(width=min(800, max(200, (page.width or 400)-100)),
                                                      height=min(
                                                          700, max(200, (page.height or 600)-200)),
                                                      scroll=ft.ScrollMode.AUTO, controls=[
                                        ft.Text(
                                            'Use Save PNG, or open the published site in Chrome or Safari if saving is blocked.'),
                                        ft.Image(src=data, fit=ft.BoxFit.CONTAIN)]),
                                    actions=[ft.Button('Save PNG', on_click=save),
                                             ft.Button('Close', on_click=lambda e: page.pop_dialog())])
            page.show_dialog(dialog)
            self.layout.status.value = 'Image preview opened.'
        except Exception as exc:
            self.layout.status.value = f'PNG preview failed: {exc}'
        finally:
            for button in buttons:
                button.disabled = False
            self.layout.update()
