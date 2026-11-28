from enum import Enum


class EligibilityReasonCodeEnum(str, Enum):
    APPLICANT_CAPACITY = "applicant_capacity"
    USER_RESTRICTIONS = "user_restrictions"

    def __str__(self) -> str:
        return str(self.value)
