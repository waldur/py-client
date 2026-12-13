from enum import Enum


class StartStepFormSourceEnum(str, Enum):
    BLANK = "blank"
    STEP = "step"
    TEMPLATE = "template"

    def __str__(self) -> str:
        return str(self.value)
