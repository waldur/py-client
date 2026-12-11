from enum import Enum


class ProjectBillingVisibilityEnum(str, Enum):
    ALL = "all"
    MANAGERS = "managers"
    NONE = "none"

    def __str__(self) -> str:
        return str(self.value)
