from enum import Enum


class ResourceReferenceScopeEnum(str, Enum):
    ORGANIZATION = "organization"
    PROJECT = "project"

    def __str__(self) -> str:
        return str(self.value)
