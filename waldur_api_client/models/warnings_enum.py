from enum import Enum


class WarningsEnum(str, Enum):
    ERROR = "error"
    ERROR_WITHOUT_REASON = "error_without_reason"
    MISSING_POSIX_IDS = "missing_posix_ids"
    NOT_PROVIDER_BACKED = "not_provider_backed"
    NO_USERNAME = "no_username"
    RESTRICTED = "restricted"
    STUCK_CREATING = "stuck_creating"
    STUCK_DELETING = "stuck_deleting"
    STUCK_VALIDATION = "stuck_validation"
    USERNAME_CONFLICT = "username_conflict"
    WITHOUT_ACCESS = "without_access"

    def __str__(self) -> str:
        return str(self.value)
