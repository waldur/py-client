from enum import Enum


class DecisionDateSourceEnum(str, Enum):
    ALLOCATION_DATE = "allocation_date"
    TARGET_DECISION_DAYS = "target_decision_days"

    def __str__(self) -> str:
        return str(self.value)
