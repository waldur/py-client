from enum import Enum


class TeamScopeEnum(str, Enum):
    CALL = "call"
    ROUND = "round"

    def __str__(self) -> str:
        return str(self.value)
