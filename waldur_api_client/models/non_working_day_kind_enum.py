from enum import Enum


class NonWorkingDayKindEnum(str, Enum):
    CALL = "call"
    CLOSURE = "closure"
    PUBLIC_HOLIDAY = "public_holiday"
    WEEKEND = "weekend"

    def __str__(self) -> str:
        return str(self.value)
