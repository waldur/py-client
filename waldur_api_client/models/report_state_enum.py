from enum import Enum


class ReportStateEnum(str, Enum):
    DUE = "due"
    SUBMITTED = "submitted"

    def __str__(self) -> str:
        return str(self.value)
