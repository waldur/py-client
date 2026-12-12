from enum import Enum


class CallCalendarEventKindEnum(str, Enum):
    CUTOFF = "cutoff"
    DECISION = "decision"
    ROUND_START = "round_start"
    STEP = "step"

    def __str__(self) -> str:
        return str(self.value)
