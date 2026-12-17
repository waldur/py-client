from enum import Enum


class InfosystemEnvironmentOEnum(str, Enum):
    CREATED = "created"
    INFOSYSTEM_NAME = "infosystem_name"
    MODIFIED = "modified"
    NAME = "name"
    VALUE_0 = "-created"
    VALUE_1 = "-infosystem_name"
    VALUE_2 = "-modified"
    VALUE_3 = "-name"

    def __str__(self) -> str:
        return str(self.value)
