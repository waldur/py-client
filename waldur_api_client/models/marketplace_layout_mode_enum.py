from enum import Enum


class MarketplaceLayoutModeEnum(str, Enum):
    CAROUSEL = "carousel"
    CLASSIC = "classic"
    SIDEBAR = "sidebar"

    def __str__(self) -> str:
        return str(self.value)
