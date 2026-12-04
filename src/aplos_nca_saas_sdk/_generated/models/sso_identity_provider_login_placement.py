from enum import Enum


class SsoIdentityProviderLoginPlacement(str, Enum):
    FORM = "form"
    HOME = "home"
    NONE = "none"

    def __str__(self) -> str:
        return str(self.value)
