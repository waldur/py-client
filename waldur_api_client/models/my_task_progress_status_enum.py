from enum import Enum


class MyTaskProgressStatusEnum(str, Enum):
    DRAFT = "draft"
    NOT_STARTED = "not_started"

    def __str__(self) -> str:
        return str(self.value)
