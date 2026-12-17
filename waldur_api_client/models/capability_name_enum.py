from enum import Enum


class CapabilityNameEnum(str, Enum):
    RHOSP17 = "rhosp17"

    def __str__(self) -> str:
        return str(self.value)
