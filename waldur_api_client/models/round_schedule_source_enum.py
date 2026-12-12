from enum import Enum


class RoundScheduleSourceEnum(str, Enum):
    CALL = "call"
    FIXED = "fixed"
    ROUND_DURATION = "round_duration"

    def __str__(self) -> str:
        return str(self.value)
