from enum import Enum


class DeliveryProblemEnum(str, Enum):
    FLAGS_NOT_APPLIED = "flags_not_applied"
    NEVER_CONFIRMED = "never_confirmed"

    def __str__(self) -> str:
        return str(self.value)
