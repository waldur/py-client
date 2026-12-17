from enum import Enum


class AvailabilityMethodEnum(str, Enum):
    APPROXIMATE = "approximate"
    EXACT = "exact"

    def __str__(self) -> str:
        return str(self.value)
