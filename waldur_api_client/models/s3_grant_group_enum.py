from enum import Enum


class S3GrantGroupEnum(str, Enum):
    ALL_USERS = "all_users"
    AUTHENTICATED_USERS = "authenticated_users"

    def __str__(self) -> str:
        return str(self.value)
