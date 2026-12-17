from enum import Enum


class DRPlanFindingCodeEnum(str, Enum):
    LEVEL_CONFLICT = "level-conflict"
    MISSING_LEVEL = "missing-level"
    NO_APPROVER = "no-approver"
    NO_CUSTODIAN = "no-custodian"
    NO_ROLES = "no-roles"
    OVER_RTO = "over-rto"
    TIMEOUT_OVER_RTO = "timeout-over-rto"
    UNSUPPORTED = "unsupported"

    def __str__(self) -> str:
        return str(self.value)
