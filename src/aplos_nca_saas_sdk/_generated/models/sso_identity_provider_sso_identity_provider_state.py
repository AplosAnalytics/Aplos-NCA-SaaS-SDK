from enum import Enum


class SsoIdentityProviderSsoIdentityProviderState(str, Enum):
    DISABLED = "disabled"
    ENABLED = "enabled"
    EXPIRED = "expired"

    def __str__(self) -> str:
        return str(self.value)
