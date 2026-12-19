from enum import Enum


class FeedbackExportCommentEnum(str, Enum):
    AS_WRITTEN = "as_written"
    SCRUB = "scrub"

    def __str__(self) -> str:
        return str(self.value)
