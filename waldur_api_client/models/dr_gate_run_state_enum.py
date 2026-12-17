from enum import Enum


class DRGateRunStateEnum(str, Enum):
    CLEARED = "cleared"
    PENDING = "pending"
    TIMED_OUT = "timed-out"

    def __str__(self) -> str:
        return str(self.value)
