from enum import Enum


class ReleaseStabilityEnum(str, Enum):
    ALPHA = "alpha"
    BETA = "beta"
    RC = "rc"
    STABLE = "stable"

    def __str__(self) -> str:
        return str(self.value)
