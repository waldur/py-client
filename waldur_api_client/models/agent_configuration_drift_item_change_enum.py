from enum import Enum


class AgentConfigurationDriftItemChangeEnum(str, Enum):
    ADDED = "added"
    CHANGED = "changed"
    REMOVED = "removed"

    def __str__(self) -> str:
        return str(self.value)
