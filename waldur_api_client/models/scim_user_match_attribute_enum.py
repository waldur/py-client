from enum import Enum


class ScimUserMatchAttributeEnum(str, Enum):
    CIVIL_NUMBER = "civil_number"
    EMAIL = "email"
    USERNAME = "username"

    def __str__(self) -> str:
        return str(self.value)
