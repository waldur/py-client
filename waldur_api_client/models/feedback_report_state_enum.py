from enum import Enum


class FeedbackReportStateEnum(str, Enum):
    DONE = "done"
    DUPLICATE = "duplicate"
    NEW = "new"
    PLANNED = "planned"
    TRIAGED = "triaged"
    WONT_FIX = "wont_fix"

    def __str__(self) -> str:
        return str(self.value)
