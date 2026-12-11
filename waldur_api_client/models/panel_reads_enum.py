from enum import Enum


class PanelReadsEnum(str, Enum):
    ALL = "all"
    OWN_PANEL = "own_panel"

    def __str__(self) -> str:
        return str(self.value)
