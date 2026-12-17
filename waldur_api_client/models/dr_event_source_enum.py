from enum import Enum


class DREventSourceEnum(str, Enum):
    SERVICE = "service"
    WALDUR = "waldur"

    def __str__(self) -> str:
        return str(self.value)
