from enum import Enum


class ProposalConfigurableFieldEnum(str, Enum):
    CONTACT_EMAILS = "contact_emails"
    DESCRIPTION = "description"
    PROJECT_SUMMARY = "project_summary"
    SCIENCE_FIELDS = "science_fields"
    SUPPORTING_DOCUMENTATION = "supporting_documentation"

    def __str__(self) -> str:
        return str(self.value)
