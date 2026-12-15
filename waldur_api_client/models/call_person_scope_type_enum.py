from enum import Enum


class CallPersonScopeTypeEnum(str, Enum):
    CALL = "call"
    PANEL = "panel"
    PROPOSAL = "proposal"
    ROUND = "round"

    def __str__(self) -> str:
        return str(self.value)
