from enum import Enum


class OfferingPromiseSourceEnum(str, Enum):
    CONTRACT = "contract"
    MEASURED = "measured"
    TARGET = "target"

    def __str__(self) -> str:
        return str(self.value)
