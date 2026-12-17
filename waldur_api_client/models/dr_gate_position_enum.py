from enum import Enum


class DRGatePositionEnum(str, Enum):
    AFTER_RESTORE = "after-restore"
    BEFORE_APPLICATIONS = "before-applications"
    BEFORE_CHECKS = "before-checks"
    BEFORE_DECOMMISSION = "before-decommission"
    BEFORE_FREEZE = "before-freeze"
    BEFORE_HANDOVER = "before-handover"
    BEFORE_LEVEL = "before-level"
    BEFORE_SWITCHOVER = "before-switchover"
    BEFORE_TEARDOWN = "before-teardown"
    BEFORE_TRANSFER = "before-transfer"

    def __str__(self) -> str:
        return str(self.value)
