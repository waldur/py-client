from enum import Enum


class CallPersonKindEnum(str, Enum):
    CALL_ROLE = "call_role"
    EVALUATOR_ROLE = "evaluator_role"
    EXPERT_CONTRACT = "expert_contract"
    PANEL_CHAIR = "panel_chair"
    PANEL_MEMBER = "panel_member"
    PANEL_VICE_CHAIR = "panel_vice_chair"

    def __str__(self) -> str:
        return str(self.value)
