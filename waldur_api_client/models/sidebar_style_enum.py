from enum import Enum


class SidebarStyleEnum(str, Enum):
    ACCENT = "accent"
    ACCENT_LIGHT = "accent-light"
    AUTO = "auto"
    DARK = "dark"
    LIGHT = "light"
    PRIMARY = "primary"

    def __str__(self) -> str:
        return str(self.value)
