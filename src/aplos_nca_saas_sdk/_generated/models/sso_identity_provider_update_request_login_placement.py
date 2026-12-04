from enum import Enum


class SsoIdentityProviderUpdateRequestLoginPlacement(str, Enum):
    BOTH = "both"
    FORM = "form"
    HOME = "home"
    NONE = "none"

    def __str__(self) -> str:
        return str(self.value)
