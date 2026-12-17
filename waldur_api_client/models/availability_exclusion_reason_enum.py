from enum import Enum


class AvailabilityExclusionReasonEnum(str, Enum):
    HIDDEN = "hidden"
    NOT_CRITICAL = "not-critical"
    OFF_PATH = "off-path"
    OPERATOR_ACCESS = "operator-access"
    SOFT_DEPENDENCY = "soft-dependency"

    def __str__(self) -> str:
        return str(self.value)
