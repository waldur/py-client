from enum import Enum


class AgentModeEnum(str, Enum):
    EVENT_PROCESS = "event_process"
    MEMBERSHIP_SYNC = "membership_sync"
    ORDER_PROCESS = "order_process"
    REPORT = "report"

    def __str__(self) -> str:
        return str(self.value)
