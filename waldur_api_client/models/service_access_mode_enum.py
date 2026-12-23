from enum import Enum


class ServiceAccessModeEnum(str, Enum):
    BOTH = "both"
    CALLS = "calls"
    MARKETPLACE = "marketplace"

    def __str__(self) -> str:
        return str(self.value)
