from enum import Enum


class ExpertAssignmentKindEnum(str, Enum):
    EVALUATOR = "evaluator"
    PANEL_CHAIR = "panel_chair"
    PANEL_MEMBER = "panel_member"
    PANEL_VICE_CHAIR = "panel_vice_chair"
    REVIEWER = "reviewer"

    def __str__(self) -> str:
        return str(self.value)
