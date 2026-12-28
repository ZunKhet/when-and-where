
"""Download the open-source header fonts before building the app."""

import time
from pathlib import Path
from urllib.request import urlretrieve
from urllib.parse import quote
from urllib.error import HTTPError, URLError


ROOT = (
    Path(__file__).resolve().parents[1]
    / "src"
    / "services"
    / "calendar_studio"
    / "themes"
    / "header_fonts"
)

FONTS = {
    "CormorantGaramond-Italic.ttf": (
        "cormorantgaramond",
        "CormorantGaramond-Italic[wght].ttf",
    ),
    "Cinzel.ttf": (
        "cinzel",
        "Cinzel[wght].ttf",
    ),
    "SpaceGrotesk.ttf": (
        "spacegrotesk",
        "SpaceGrotesk[wght].ttf",
    ),
    "PlayfairDisplay.ttf": (
        "playfairdisplay",
        "PlayfairDisplay[wght].ttf",
    ),
    "Orbitron.ttf": (
        "orbitron",
        "Orbitron[wght].ttf",
    ),
    "Raleway.ttf": (
        "raleway",
        "Raleway[wght].ttf",
    ),
}


def download_with_retry(url, destination, retries=5):
    destination = Path(destination)

    if destination.is_file() and destination.stat().st_size > 0:
        print(f"Already installed: {destination.name}")
        return

    temporary_file = destination.with_suffix(
        destination.suffix + ".tmp"
    )

    for attempt in range(retries):
        try:
            print(
                f"Downloading {destination.name} "
                f"({attempt + 1}/{retries})"
            )

            urlretrieve(url, temporary_file)

            temporary_file.replace(destination)

            print(f"Successfully downloaded: {destination.name}")
            return

        except (HTTPError, URLError, TimeoutError) as error:
            temporary_file.unlink(missing_ok=True)

            if isinstance(error, HTTPError):
                if error.code not in (429, 500, 502, 503, 504):
                    raise

            if attempt == retries - 1:
                print(f"Failed to download: {destination.name}")
                raise

            delay = 5 * (2 ** attempt)

            print(f"Download error: {error}")
            print(f"Retrying in {delay} seconds...")

            time.sleep(delay)


def main():
    ROOT.mkdir(parents=True, exist_ok=True)

    print("Installing calendar header fonts...")
    print(f"Destination: {ROOT}")

    for target, (family, source) in FONTS.items():
        base = (
            "https://raw.githubusercontent.com/"
            "google/fonts/main/ofl/"
            f"{family}/"
        )

        # Download the font.
        download_with_retry(
            base + quote(source),
            ROOT / target,
        )

        # Download the corresponding license.
        download_with_retry(
            base + "OFL.txt",
            ROOT / f"{family}-OFL.txt",
        )

    print("\nAll header fonts and licenses installed successfully.")


if __name__ == "__main__":
    main()
