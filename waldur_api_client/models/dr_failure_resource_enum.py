from enum import Enum


class DRFailureResourceEnum(str, Enum):
    COMPUTE = "compute"
    IMAGE = "image"
    NETWORK = "network"
    QUOTA = "quota"
    STORE = "store"
    VOLUME = "volume"

    def __str__(self) -> str:
        return str(self.value)
