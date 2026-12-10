from enum import Enum


class PublicOfferingDetailsOEnum(str, Enum):
    CREATED = "created"
    NAME = "name"
    STATE = "state"
    TYPE = "type"
    VALUE_0 = "-created"
    VALUE_1 = "-name"
    VALUE_2 = "-state"
    VALUE_3 = "-type"

    def __str__(self) -> str:
        return str(self.value)
