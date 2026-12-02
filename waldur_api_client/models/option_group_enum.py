from enum import Enum


class OptionGroupEnum(str, Enum):
    ACCESS = "access"
    ADDONS = "addons"
    ADVANCED = "advanced"
    BILLING = "billing"
    COMPUTE = "compute"
    CREDENTIALS = "credentials"
    MAIN = "main"
    NETWORKING = "networking"
    SECURITY = "security"
    STORAGE = "storage"
    SUPPORT = "support"

    def __str__(self) -> str:
        return str(self.value)
