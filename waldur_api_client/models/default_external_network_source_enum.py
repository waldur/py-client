from enum import Enum


class DefaultExternalNetworkSourceEnum(str, Enum):
    CLOUD = "cloud"
    ORGANIZATION = "organization"

    def __str__(self) -> str:
        return str(self.value)
