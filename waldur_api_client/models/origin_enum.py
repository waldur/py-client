from enum import Enum


class OriginEnum(str, Enum):
    MANUAL = "manual"
    SELECTOR = "selector"

    def __str__(self) -> str:
        return str(self.value)
