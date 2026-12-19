from enum import Enum


class FeedbackExportTimestampsEnum(str, Enum):
    DATE = "date"
    DATETIME = "datetime"

    def __str__(self) -> str:
        return str(self.value)
