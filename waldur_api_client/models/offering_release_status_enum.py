from enum import Enum


class OfferingReleaseStatusEnum(str, Enum):
    AVAILABLE = "available"
    DEPRECATED = "deprecated"

    def __str__(self) -> str:
        return str(self.value)
