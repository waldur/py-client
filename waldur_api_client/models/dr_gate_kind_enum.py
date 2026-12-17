from enum import Enum


class DRGateKindEnum(str, Enum):
    APPROVAL = "approval"
    MANUAL = "manual"
    SECRET = "secret"

    def __str__(self) -> str:
        return str(self.value)
