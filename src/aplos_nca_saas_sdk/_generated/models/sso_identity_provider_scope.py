from enum import Enum


class SsoIdentityProviderScope(str, Enum):
    PLATFORM = "platform"
    TENANT = "tenant"

    def __str__(self) -> str:
        return str(self.value)
