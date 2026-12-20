from enum import Enum


class ProposalRoleAssignmentApprovalStateEnum(str, Enum):
    APPROVED = "approved"
    PROPOSED = "proposed"
    REJECTED = "rejected"
    VALUE_0 = ""

    def __str__(self) -> str:
        return str(self.value)
