from enum import Enum


class LimitDecreasePolicyEnum(str, Enum):
    CREDIT = "credit"
    STRETCH_PAID_TERM = "stretch_paid_term"

    def __str__(self) -> str:
        return str(self.value)
