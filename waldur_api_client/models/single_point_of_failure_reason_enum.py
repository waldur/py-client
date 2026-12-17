from enum import Enum


class SinglePointOfFailureReasonEnum(str, Enum):
    SINGLE_COPY = "single-copy"
    SINGLE_SITE = "single-site"

    def __str__(self) -> str:
        return str(self.value)
