from enum import Enum


class ResultNoticeEnum(str, Enum):
    AWARD_RESPONSE = "award_response"
    DECISION = "decision"

    def __str__(self) -> str:
        return str(self.value)
