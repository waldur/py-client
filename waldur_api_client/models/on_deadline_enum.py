from enum import Enum


class OnDeadlineEnum(str, Enum):
    HOLD = "hold"
    LAPSE = "lapse"

    def __str__(self) -> str:
        return str(self.value)
