from enum import Enum


class MissingOfferingUserKindEnum(str, Enum):
    MISSING = "missing"
    WAITING_FOR_CONSENT = "waiting_for_consent"

    def __str__(self) -> str:
        return str(self.value)
