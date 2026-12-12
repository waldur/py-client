from enum import Enum


class RoundScheduleWarningEnum(str, Enum):
    BEFORE_START = "before_start"
    NON_WORKING_DAY = "non_working_day"
    NO_DURATION = "no_duration"
    PAST_DECISION_DATE = "past_decision_date"

    def __str__(self) -> str:
        return str(self.value)
