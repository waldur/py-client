from enum import Enum


class EstimateChangeActionEnum(str, Enum):
    ADD = "add"
    REMOVE = "remove"
    RESIZE = "resize"
    SWITCH = "switch"

    def __str__(self) -> str:
        return str(self.value)
