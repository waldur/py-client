from enum import Enum


class ContributionApprovalStatusEnum(str, Enum):
    APPROVED = "approved"
    PENDING = "pending"
    RETURNED = "returned"
    SUPERSEDED = "superseded"

    def __str__(self) -> str:
        return str(self.value)
