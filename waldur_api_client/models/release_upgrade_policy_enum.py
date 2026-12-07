from enum import Enum


class ReleaseUpgradePolicyEnum(str, Enum):
    ANY = "any"
    MINOR = "minor"
    NONE = "none"
    PATCH = "patch"

    def __str__(self) -> str:
        return str(self.value)
