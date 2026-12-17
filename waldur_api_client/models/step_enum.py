from enum import Enum


class StepEnum(str, Enum):
    BOOTING = "booting"
    FINALIZING = "finalizing"
    PREPARING = "preparing"
    READING = "reading"
    STORED = "stored"
    WAITING = "waiting"

    def __str__(self) -> str:
        return str(self.value)
