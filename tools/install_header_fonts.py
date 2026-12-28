"""Optional: fetch the proposed open-source fonts before building the app."""
from pathlib import Path
from urllib.request import urlretrieve
from urllib.parse import quote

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
        urlretrieve(base+quote(source), ROOT/target)
        urlretrieve(base+'OFL.txt', ROOT/(family+'-OFL.txt'))
        print(target)
