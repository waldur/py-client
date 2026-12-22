from enum import Enum


class WorkflowVersionReason(str, Enum):
    ACTIVATED = "activated"
    APPLIED_TEMPLATE = "applied_template"
    CREATED = "created"
    CREATED_FROM_TEMPLATE = "created_from_template"
    DUPLICATED = "duplicated"
    EDITED = "edited"
    IMPORTED = "imported"

    def __str__(self) -> str:
        return str(self.value)
