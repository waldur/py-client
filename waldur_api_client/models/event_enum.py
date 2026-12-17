from enum import Enum


class EventEnum(str, Enum):
    ABORTED = "aborted"
    ACCEPTED = "accepted"
    COMPLETED = "completed"
    FAILED = "failed"
    PACKAGE_STORED = "package-stored"
    PROGRESS = "progress"
    STARTED = "started"
    STATE_CHANGED = "state-changed"
    VALIDATION_SUMMARY = "validation-summary"

    def __str__(self) -> str:
        return str(self.value)
