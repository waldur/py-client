from enum import Enum


class DRValidationLevelEnum(str, Enum):
    APPLICATION = "application"
    CONNECTIVITY = "connectivity"
    INFRASTRUCTURE = "infrastructure"
    PACKAGE = "package"

    def __str__(self) -> str:
        return str(self.value)
