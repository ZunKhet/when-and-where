import flet as ft


def configure_theme(page: ft.Page):

    page.theme_mode = ft.ThemeMode.DARK

    page.theme = ft.Theme(
        color_scheme_seed=ft.Colors.INDIGO
    )
