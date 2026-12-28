from . import CalendarTheme
from .botanical import BotanicalRenderer
from .celestial import CelestialRenderer
from .minimalist import MinimalistRenderer
from .geometric import GeometricRenderer
from .library import LibraryRenderer
from .cybernetic import CyberneticRenderer

RENDERERS = {
    CalendarTheme.BOTANICAL: BotanicalRenderer(),
    CalendarTheme.CELESTIAL: CelestialRenderer(),
    CalendarTheme.GEOMETRIC: GeometricRenderer(),
    CalendarTheme.LIBRARY: LibraryRenderer(),
    CalendarTheme.CYBERNETIC: CyberneticRenderer(),
    CalendarTheme.MINIMALIST: MinimalistRenderer(),
}
