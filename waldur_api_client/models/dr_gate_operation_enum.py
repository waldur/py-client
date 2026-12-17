from enum import Enum


class DRGateOperationEnum(str, Enum):
    FAILBACK = "failback"
    RECOVER = "recover"
    VALIDATE = "validate"

    def __str__(self) -> str:
        return str(self.value)
