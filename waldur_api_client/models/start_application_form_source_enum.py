from enum import Enum


class StartApplicationFormSourceEnum(str, Enum):
    BLANK = "blank"
    CALL = "call"
    TEMPLATE = "template"

    def __str__(self) -> str:
        return str(self.value)
