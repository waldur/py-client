from enum import Enum


class AddressModeEnum(str, Enum):
    DHCP = "dhcp"
    PRESERVE = "preserve"
    STATIC_REMAP = "static-remap"

    def __str__(self) -> str:
        return str(self.value)
