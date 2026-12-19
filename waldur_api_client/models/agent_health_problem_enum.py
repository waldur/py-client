from enum import Enum


class AgentHealthProblemEnum(str, Enum):
    OUTDATED = "outdated"
    SILENT = "silent"
    UNKNOWN_VERSION = "unknown_version"

    def __str__(self) -> str:
        return str(self.value)
