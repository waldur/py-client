from enum import Enum


class NotificationPreviewDeadlineSourceEnum(str, Enum):
    CALL = "call"
    EXAMPLE = "example"
    FIXED = "fixed"
    ROUND_DURATION = "round_duration"

    def __str__(self) -> str:
        return str(self.value)
