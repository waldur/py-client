from enum import Enum


class OptionVisibleIfOperatorEnum(str, Enum):
    IN = "in"
    NOT_EMPTY = "not_empty"

    def __str__(self) -> str:
        return str(self.value)
