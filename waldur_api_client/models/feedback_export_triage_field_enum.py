from enum import Enum


class FeedbackExportTriageFieldEnum(str, Enum):
    ASSIGNEE = "assignee"
    INTERNAL_NOTE = "internal_note"
    RESOLUTION_MESSAGE = "resolution_message"

    def __str__(self) -> str:
        return str(self.value)
