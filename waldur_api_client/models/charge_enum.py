from enum import Enum


class ChargeEnum(str, Enum):
    MONTHLY = "monthly"
    ONE_TIME = "one_time"

    def __str__(self) -> str:
        return str(self.value)
