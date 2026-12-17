from enum import Enum


class SupportEnum(str, Enum):
    DEGRADED = "degraded"
    DROPPED = "dropped"
    FAITHFUL = "faithful"
    UNKNOWN = "unknown"
    UNSUPPORTED = "unsupported"

    def __str__(self) -> str:
        return str(self.value)
