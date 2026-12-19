from enum import Enum


class FeedbackExportAuthorEnum(str, Enum):
    DROP = "drop"
    PSEUDONYM = "pseudonym"

    def __str__(self) -> str:
        return str(self.value)
