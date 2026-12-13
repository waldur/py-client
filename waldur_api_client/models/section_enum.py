from enum import Enum


class SectionEnum(str, Enum):
    BACKEND_SETTING = "backend_setting"
    COMPONENT = "component"
    OFFERING = "offering"
    POLICY = "policy"
    ROLE = "role"
    SETTING = "setting"

    def __str__(self) -> str:
        return str(self.value)
