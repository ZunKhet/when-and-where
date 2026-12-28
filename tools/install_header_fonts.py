"""Optional: fetch the proposed open-source fonts before building the app."""
from pathlib import Path
from urllib.request import download_with_retry
from urllib.parse import quote
import time
from urllib.request import download_with_retry
from urllib.error import HTTPError, URLError


def download_with_retry(url, destination, retries=5):
    for attempt in range(retries):
        try:
            download_with_retry(url, destination)
            return

        except (HTTPError, URLError) as error:
            if isinstance(error, HTTPError):
                if error.code not in (429, 500, 502, 503, 504):
                    raise

            if attempt == retries - 1:
                raise

            delay = 5 * (2 ** attempt)

            print(f"Download failed: {error}")
            print(f"Retrying in {delay} seconds...")

            time.sleep(delay)


ROOT = Path(__file__).resolve(
).parents[1] / 'src' / 'services' / 'calendar_studio' / 'themes' / 'header_fonts'
FONTS = {
    'CormorantGaramond-Italic.ttf': ('cormorantgaramond', 'CormorantGaramond-Italic[wght].ttf'),
    'Cinzel.ttf': ('cinzel', 'Cinzel[wght].ttf'),
    'SpaceGrotesk.ttf': ('spacegrotesk', 'SpaceGrotesk[wght].ttf'),
    'PlayfairDisplay.ttf': ('playfairdisplay', 'PlayfairDisplay[wght].ttf'),
    'Orbitron.ttf': ('orbitron', 'Orbitron[wght].ttf'),
    'Raleway.ttf': ('raleway', 'Raleway[wght].ttf'),
}
if __name__ == '__main__':
    ROOT.mkdir(parents=True, exist_ok=True)
    for target, (family, source) in FONTS.items():
        base = 'https://raw.githubusercontent.com/google/fonts/main/ofl/'+family+'/'
        download_with_retry(base+quote(source), ROOT/target)
        download_with_retry(base+'OFL.txt', ROOT/(family+'-OFL.txt'))
        print(target)
