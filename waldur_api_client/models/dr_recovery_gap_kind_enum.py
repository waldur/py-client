from enum import Enum


class DRRecoveryGapKindEnum(str, Enum):
    COMPONENT_WITHOUT_CHECKS = "component-without-checks"
    NO_PACKAGE = "no-package"
    NO_TARGET_PROFILE = "no-target-profile"
    SECRET_WITHOUT_SOURCE = "secret-without-source"
    SINGLE_POINT_OF_FAILURE = "single-point-of-failure"

    def __str__(self) -> str:
        return str(self.value)
