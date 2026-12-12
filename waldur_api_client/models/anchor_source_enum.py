from enum import Enum


class AnchorSourceEnum(str, Enum):
    CUTOFF = "cutoff"
    EVALUATION_STARTED = "evaluation_started"
    START = "start"

    def __str__(self) -> str:
        return str(self.value)
