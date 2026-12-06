from enum import Enum


class CodesEnum(str, Enum):
    MEMBER_ACCESS_RESTRICTED = "member_access_restricted"
    NOT_SYNCED = "not_synced"
    NO_BACKEND_ID = "no_backend_id"

    def __str__(self) -> str:
        return str(self.value)
