from enum import Enum


class CallPositionsEnum(str, Enum):
    EVALUATOR_ROLE = "evaluator_role"
    EXPERT_CONTRACT = "expert_contract"
    PANEL_CHAIR = "panel_chair"
    REVIEWER_POOL = "reviewer_pool"

    def __str__(self) -> str:
        return str(self.value)
