from enum import Enum


class FeedbackCollectorOEnum(str, Enum):
    CREATED = "created"
    NAME = "name"
    PRIORITY = "priority"
    VALUE_0 = "-created"
    VALUE_1 = "-name"
    VALUE_2 = "-priority"

    def __str__(self) -> str:
        return str(self.value)
