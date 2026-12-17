from enum import Enum


class DRRecoveryPlanSourceEnum(str, Enum):
    MANIFEST = "manifest"
    PACKAGE = "package"

    def __str__(self) -> str:
        return str(self.value)
