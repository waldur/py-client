from enum import Enum


class ContractStateEnum(str, Enum):
    NONE = "none"
    NOT_REQUIRED = "not_required"
    SENT = "sent"
    SIGNED = "signed"

    def __str__(self) -> str:
        return str(self.value)
