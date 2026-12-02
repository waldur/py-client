from enum import Enum


class AutoApprovedByRuleScopeEnum(str, Enum):
    CUSTOMER = "customer"
    PROJECT = "project"

    def __str__(self) -> str:
        return str(self.value)
