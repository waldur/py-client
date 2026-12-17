from enum import Enum


class DRPlanRowTypeEnum(str, Enum):
    GATE = "gate"
    STEP = "step"

    def __str__(self) -> str:
        return str(self.value)
