from enum import StrEnum
from dataclasses import dataclass

MONTH_NAME_MAP = {1: "January", 2: "February", 3: "March", 4: "April", 5: "May", 6: "June",
                  7: "July", 8: "August", 9: "September", 10: "October", 11: "November", 12: "December"}

DAY_OF_WEEK_MAP = {1: "Sunday", 2: "Monday", 3: "Tuesday",
                   4: "Wednesday", 5: "Thursday", 6: "Friday", 7: "Saturday"}


@dataclass
class DateInfo:
    day: int = 1
    day_of_week: int = 1
    month: int = 1
    year: int = 1900
    is_birthday: bool = False
    is_special_day: bool = False
    description: str | None = None
    is_valid_date: bool = True
