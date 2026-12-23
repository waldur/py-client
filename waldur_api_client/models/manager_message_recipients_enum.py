from enum import Enum


class ManagerMessageRecipientsEnum(str, Enum):
    APPLICANT = "applicant"
    REVIEWERS = "reviewers"
    TEAM = "team"

    def __str__(self) -> str:
        return str(self.value)
