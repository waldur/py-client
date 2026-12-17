from enum import Enum


class DRPlanRowStageEnum(str, Enum):
    BOOT = "boot"
    CAPTURE = "capture"
    CHECKS = "checks"
    DECOMMISSION = "decommission"
    FREEZE = "freeze"
    HANDOVER = "handover"
    RESTORE = "restore"
    SWITCHOVER = "switchover"
    TEARDOWN = "teardown"
    TRANSFER = "transfer"

    def __str__(self) -> str:
        return str(self.value)
