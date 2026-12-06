from enum import Enum


class OfferingLevelWarningCodeEnum(str, Enum):
    AGENT_DISCONNECTED = "agent_disconnected"
    USERNAMES_DISABLED = "usernames_disabled"
    USERNAMES_NOT_GENERATED = "usernames_not_generated"

    def __str__(self) -> str:
        return str(self.value)
