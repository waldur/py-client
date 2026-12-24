from enum import Enum


class FeedbackReportBackendIdImportRowResultStatusEnum(str, Enum):
    CONFLICT = "conflict"
    INVALID = "invalid"
    SET = "set"
    UNCHANGED = "unchanged"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
