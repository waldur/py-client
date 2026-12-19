from enum import Enum


class FeedbackExportOrganizationsEnum(str, Enum):
    DROP = "drop"
    KEEP = "keep"
    PSEUDONYM = "pseudonym"

    def __str__(self) -> str:
        return str(self.value)
