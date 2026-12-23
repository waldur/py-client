from enum import Enum


class ResourceSyncProgressStatusEnum(str, Enum):
    BEHIND = "behind"
    NOT_SERVED = "not_served"
    STALLED = "stalled"
    UP_TO_DATE = "up_to_date"

    def __str__(self) -> str:
        return str(self.value)
