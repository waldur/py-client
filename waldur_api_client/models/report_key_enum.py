from enum import Enum


class ReportKeyEnum(str, Enum):
    PINNED = "pinned"
    UNPINNED = "unpinned"

    def __str__(self) -> str:
        return str(self.value)
