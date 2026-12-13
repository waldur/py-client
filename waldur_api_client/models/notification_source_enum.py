from enum import Enum


class NotificationSourceEnum(str, Enum):
    EMAIL_LOG = "email_log"
    RECORD = "record"

    def __str__(self) -> str:
        return str(self.value)
