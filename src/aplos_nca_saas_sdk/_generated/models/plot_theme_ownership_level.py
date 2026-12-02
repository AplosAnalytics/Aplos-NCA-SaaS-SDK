from enum import Enum


class PlotThemeOwnershipLevel(str, Enum):
    SYSTEM = "system"
    TENANT = "tenant"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
