from enum import Enum


class SsoIdentityProviderUpdateRequestStatus(str, Enum):
    DISABLED = "disabled"
    ENABLED = "enabled"

    def __str__(self) -> str:
        return str(self.value)
