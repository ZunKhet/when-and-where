import calendar
from dataclasses import dataclass

MONTH_NAME_MAP = {1: "January", 2: "February", 3: "March", 4: "April", 5: "May", 6: "June",
                  7: "July", 8: "August", 9: "September", 10: "October", 11: "November", 12: "December"}

DAY_OF_WEEK_MAP = dict(enumerate(calendar.day_name))


@dataclass
class DateInfo:
    day: int = 0
    week_day: int = 0
    month: int = 0
    year: int = 0
    is_birthday: bool = False
    is_special_day: bool = False
    description: str | None = None
    is_valid_date: bool = False
    palette_month: int | None = None


class CalendarEngine:

    def __init__(
        self,
        first_weekday: int = calendar.MONDAY
    ):
        self.calendar = calendar.Calendar(first_weekday)

    def get_month(
        self,
        year: int,
        month: int,
        fixed_rows: bool = True
    ) -> list[list[int]]:

        weeks = self.calendar.monthdayscalendar(
            year, month
        )

        if fixed_rows:
            weeks += [
                [0] * 7
                for _ in range(6 - len(weeks))
            ]

        return weeks


CALENDAR_ENGINE = CalendarEngine()


def make_date_info(year, month, day, birthday=None, palette_month=None):
    from datetime import date
    return DateInfo(year=year, month=month, day=day, palette_month=palette_month,
        week_day=date(year, month, day).weekday() if day else 0,
        is_valid_date=day != 0,
        is_birthday=bool(day and birthday and (month, day) == (birthday.month, birthday.day)))


def picker_calendar_date(value, timezone_offset_minutes=None):
    """Recover a date-only picker selection from a serialized datetime.

    Offset is local minus UTC in minutes, when supplied by the client.
    Without it, recover the nearest midnight (suitable for UTC+7).
    """
    from datetime import datetime, timedelta, timezone
    if not isinstance(value, datetime):
        return value
    if not (value.hour or value.minute or value.second or value.microsecond):
        return value.date()
    if timezone_offset_minutes is not None:
        utc = value.astimezone(timezone.utc) if value.tzinfo else value.replace(tzinfo=timezone.utc)
        return (utc + timedelta(minutes=timezone_offset_minutes)).date()
    return (value + timedelta(hours=12)).date()
