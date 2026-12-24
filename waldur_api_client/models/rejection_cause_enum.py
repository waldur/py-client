from enum import Enum


class RejectionCauseEnum(str, Enum):
    DECLINED = "declined"
    EXPIRED = "expired"
    PROPOSAL_DECIDED = "proposal_decided"
    STEP_COMPLETED = "step_completed"
    WITHDRAWN = "withdrawn"

    def __str__(self) -> str:
        return str(self.value)
