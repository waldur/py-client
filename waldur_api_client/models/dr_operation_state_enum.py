from enum import Enum


class DROperationStateEnum(str, Enum):
    ABORTED = "ABORTED"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    WAITING_INPUT = "WAITING_INPUT"

    def __str__(self) -> str:
        return str(self.value)
