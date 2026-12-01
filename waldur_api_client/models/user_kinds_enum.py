from enum import Enum


class UserKindsEnum(str, Enum):
    REGULAR = "regular"
    STAFF = "staff"
    SUPPORT = "support"

    def __str__(self) -> str:
        return str(self.value)
