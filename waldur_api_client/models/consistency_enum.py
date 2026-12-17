from enum import Enum


class ConsistencyEnum(str, Enum):
    CRASH = "crash"
    QUIESCED = "quiesced"

    def __str__(self) -> str:
        return str(self.value)
