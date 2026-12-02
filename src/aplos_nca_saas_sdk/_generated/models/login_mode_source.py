from enum import Enum


class LoginModeSource(str, Enum):
    LEGACY = "legacy"
    PARAMETER = "parameter"

    def __str__(self) -> str:
        return str(self.value)
