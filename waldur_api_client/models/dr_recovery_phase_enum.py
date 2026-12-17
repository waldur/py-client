from enum import Enum


class DRRecoveryPhaseEnum(str, Enum):
    APPLICATIONS = "applications"
    INFRASTRUCTURE = "infrastructure"

    def __str__(self) -> str:
        return str(self.value)
