from enum import Enum


class NotificationDeliveryStatusEnum(str, Enum):
    DISABLED = "disabled"
    FAILED = "failed"
    OPTED_OUT = "opted_out"
    SENT = "sent"

    def __str__(self) -> str:
        return str(self.value)
