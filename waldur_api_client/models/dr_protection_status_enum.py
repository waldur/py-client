from enum import Enum


class DRProtectionStatusEnum(str, Enum):
    NONE = "none"
    OK = "ok"
    STALE = "stale"

    def __str__(self) -> str:
        return str(self.value)
