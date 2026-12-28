# When & Where

Exploring the coordinates of existence.

Calendar Studio is an artistic calendar generator built with Python and Flet. Choose a year, month and theme, highlight a recurring birthday, and export a monthly or annual PNG.

## Themes

Botanical · Celestial · Geometric · Library · Cybernetic · Minimalist

All themes share twelve elemental monthly colors. Gold is reserved for birthdays. Calendars start on Monday; Library weekday numerals start with Sunday as I.

## Local development

Install Python 3.13 and [uv](https://docs.astral.sh/uv/), then run from the repository root:

```sh
uv sync --python 3.13
uv run python tools/install_header_fonts.py
uv run flet run --web
```

The font installer fetches the six Google Fonts and their OFL licenses. The fonts are stored alongside the Python header renderer so they remain available to Pillow in a static web build. Without them, fallback fonts are used.

## Tests

```sh
uv run python -m pytest -q
```

## Static web build

```sh
uv run flet build web --yes --python-version 3.13 --base-url /when-and-where/ --route-url-strategy hash
uv run flet serve
```

Open the URL printed by Flet. For a root-hosted local build use `--base-url /` instead. Test all themes, birthday selection, both PNG downloads and route refresh in the static build, not just `flet run --web`.

## GitHub Pages

1. Push the repository to GitHub (branch `main`).
2. Open Settings → Pages and choose GitHub Actions as the source.
3. Open Actions and run **Build and deploy to GitHub Pages**, or push another commit.
4. Once deployment succeeds, open the URL shown in the deployment job.

The workflow installs dependencies and fonts, runs the rendering tests, builds a static site with the repository-specific base URL and hash routing, and deploys `build/web`. No backend server is required. Pull requests build but do not deploy.

## License

MIT — Copyright (c) 2026 Zun Khet Wai. Downloaded fonts are distributed under their respective SIL Open Font Licenses.
