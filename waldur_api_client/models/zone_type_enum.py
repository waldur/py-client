from enum import Enum


class ZoneTypeEnum(str, Enum):
    PRIMARY = "PRIMARY"
    SECONDARY = "SECONDARY"

    def __str__(self) -> str:
        return str(self.value)
