from enum import StrEnum


class CalendarTheme(StrEnum):
    BOTANICAL = 'botanical'
    CELESTIAL = 'celestial'
    GEOMETRIC = 'geometric'
    LIBRARY = 'library'
    CYBERNETIC = 'cybernetic'
    MINIMALIST = 'minimalist'

    @property
    def label(self) -> str:
        return self.value.title()
