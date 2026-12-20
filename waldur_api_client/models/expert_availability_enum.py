from enum import Enum


class ExpertAvailabilityEnum(str, Enum):
    AVAILABLE = "available"
    UNAVAILABLE = "unavailable"

    def __str__(self) -> str:
        return str(self.value)
