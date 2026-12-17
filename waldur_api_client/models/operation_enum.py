from enum import Enum


class OperationEnum(str, Enum):
    ABORT = "abort"
    BACKUP = "backup"
    PRUNE = "prune"
    RECOVER = "recover"
    VALIDATE = "validate"

    def __str__(self) -> str:
        return str(self.value)
