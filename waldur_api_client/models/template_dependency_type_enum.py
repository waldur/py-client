from enum import Enum


class TemplateDependencyTypeEnum(str, Enum):
    CONNECTS_TO = "connects_to"
    DEPENDS_ON = "depends_on"

    def __str__(self) -> str:
        return str(self.value)
