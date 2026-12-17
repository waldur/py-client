from enum import Enum


class EnvironmentKindEnum(str, Enum):
    DEVELOPMENT = "development"
    PRODUCTION = "production"
    STAGING = "staging"
    TEST = "test"

    def __str__(self) -> str:
        return str(self.value)
