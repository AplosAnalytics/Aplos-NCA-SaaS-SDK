from enum import Enum


class SsoIdentityProviderUpdateRequestLoginVisibility(str, Enum):
    HIDDEN = "hidden"
    LISTED = "listed"

    def __str__(self) -> str:
        return str(self.value)
