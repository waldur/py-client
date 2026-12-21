from enum import Enum


class ExtendedContributionStatusEnum(str, Enum):
    EXTENDED = "extended"
    REFUSED = "refused"

    def __str__(self) -> str:
        return str(self.value)
