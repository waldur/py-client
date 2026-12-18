from enum import Enum


class ProposalAdministrativeCheckResultStatusEnum(str, Enum):
    FAIL = "fail"
    PASS = "pass"
    WARNING = "warning"

    def __str__(self) -> str:
        return str(self.value)
