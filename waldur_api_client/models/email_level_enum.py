from enum import Enum


class EmailLevelEnum(str, Enum):
    ALL = "all"
    MENTIONS = "mentions"
    OFF = "off"

    def __str__(self) -> str:
        return str(self.value)
