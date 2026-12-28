# Calendar Studio update

Replace your existing src directory with this src directory (keep your root pyproject.toml).
Add `pillow>=10.1` to your existing project dependencies in pyproject.toml, and install locally with `pip install "pillow>=10.1"`. Rebuild the static Flet web app after adding the dependency; Pillow must be bundled for browser execution.

Run from the project root with `flet run --web`. The source uses the same modern Flet API conventions as the previous archive, including async FilePicker.save_file with src_bytes for browser downloads. Flet runtime and static browser build have not been tested in the editing environment.

Calendar cells are 150 logical pixels; vertical page scrolling and horizontal grid scrolling are enabled. Change CELL_SIZE in calendar_layout.py to adjust. Birthdays recur by month/day; Feb 29 is highlighted only in leap years. Selection stays in memory during the view session. PNG exports use shared theme geometry and Pillow's default scalable font, so font rendering differs slightly from Flet. Annual layout is 3 columns by 4 rows. No backend is needed.

Tests: from src run `python -m unittest discover -s tests`.

V3: Centered fixed-width scroll container; date picker normalization for UTC+7 serialized midnight. The fallback rounds non-midnight timestamps to the nearest midnight, which is not reliable for all world time zones (notably UTC+12 to +14); browser runtime verification is pending. Birthday recurrence and PNG exports share month/day matching.

V4 Botanical: seven rounded Bézier petals, Monday at top and clockwise weekdays; one saturated petal, six lighter petals, twelve monthly palettes, dark filled center with white day number. Birthdays use a dedicated gold palette without an extra ring. Screen and PNG use the same sampled geometry. Other themes remain unchanged. No new dependencies. Petal shape and palette are constants in themes/botanical.py; no extra selector or leaves added.

Opacity update: inactive regular petals use 25% alpha; active petal and base remain opaque. Birthday petals remain opaque. PNG exports blend alpha on the calendar background.

## Botanical and Celestial refresh
- Botanical: confirmed fresh twelve-color palette; existing Bézier geometry, opacity, and birthday treatment unchanged.
- Celestial: seven four-point stars, heptagram connections, monthly neon palette, dark date base, golden birthday, weekday highlight. Ten nested translucent disks per halo approximate glow without external assets or new dependencies.
- Both use the existing shared screen/export surface. Nine automated tests pass; monthly previews and annual Celestial PNG generated. Flet is not installed in the test environment, so live browser rendering/performance remains unverified.

## Minimalist: Orbiting Dot

One thin ring and one monthly accent dot, with Monday at twelve o'clock and
weekdays proceeding clockwise. Date numbers have no filled background.
Birthdays use gold for the ring, dot and number. The shared drawing surface
supports both Flet and PNG export without new dependencies. The palette is
muted Nordic-inspired; typography uses the existing shared font renderer.

## Geometric — Sevenfold Paradox
- Seven rotated polygonal beams with translucent faces, bevel highlights and layered edge glow.
- Monday at top; active weekday drawn last. Twelve luminous monthly colors; all birthday beams gold.
- Shared Flet/Pillow geometry; no extra dependencies. Pseudo-3D, not a rigorously impossible object.
- Minimalist moved to the end of CalendarTheme and renderer registry; selector follows enum order.
- 15 automated tests pass, including monthly and annual PNG exports. Live Flet not tested (not installed).

## Library — Featured Volume
Replaces Mystical. Six smaller books surround the featured weekday volume, with Roman weekday numerals, deterministic book heights, monthly colors, glow, and gold birthday editions. Uses shared polygon and text drawing for Flet and PNG exports. Minimalist remains last. Existing app typography and fixed six-row layout are retained. Live Flet rendering has not been tested in this environment.

## Cybernetic — Central Processor
Sixth theme, inserted before Minimalist. Seven fixed circuit paths, neon monthly colors, gold birthday lighting, and shared seven-segment digit geometry for Flet and PNG. No new dependencies. Live Flet rendering has not been tested in this environment.

Library correction: Roman weekday numbering starts on Sunday (I), while calendar columns remain Monday-first.

## Shared elemental palette
All six renderers import MONTH_COLORS from themes/palette.py. Existing geometry, glow and opacity are retained. Minimalist's ring now uses the monthly accent at its existing opacity. Birthday gold and Library Sunday-first numerals are unchanged. 24 automated tests passed; annual PNG export verified for all six themes. Live Flet rendering not tested.

## Theme headers
All six themes use shared Pillow header artwork in the web view and PNG exports. Geometric weekday labels have no frames. The header is taller than before, with a consistent height across themes. Date geometry is unchanged.

For the exact proposed typefaces, run `python tools/install_header_fonts.py` from `src` before running or building the app. The script downloads open-source font files and licenses into `assets/header_fonts`. Include those assets in the web build. If absent, available system fonts or Pillow's default font are used. The font download and live Flet browser rendering have not been tested in this environment.
