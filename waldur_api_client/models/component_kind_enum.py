from enum import Enum


class ComponentKindEnum(str, Enum):
    BOUND = "bound"
    EXTERNAL = "external"
    PLANNED = "planned"
    REFERENCE = "reference"

    def __str__(self) -> str:
        return str(self.value)
