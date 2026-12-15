from enum import Enum


class AutofillSourceEnum(str, Enum):
    EMAIL = "email"
    FIRST_NAME = "first_name"
    FULL_NAME = "full_name"
    JOB_TITLE = "job_title"
    LAST_NAME = "last_name"
    ORCID = "orcid"
    ORGANIZATION = "organization"
    PHONE_NUMBER = "phone_number"

    def __str__(self) -> str:
        return str(self.value)
