from enum import Enum


class TicketDescriptionFormatEnum(str, Enum):
    TEXT = "text"
    YAML = "yaml"

    def __str__(self) -> str:
        return str(self.value)
