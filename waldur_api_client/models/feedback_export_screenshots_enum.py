from enum import Enum


class FeedbackExportScreenshotsEnum(str, Enum):
    NONE = "none"
    SHAREABLE = "shareable"

    def __str__(self) -> str:
        return str(self.value)
