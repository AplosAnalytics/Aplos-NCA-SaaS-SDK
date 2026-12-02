from enum import Enum


class SsoIdentityProviderRegisterRequestScope(str, Enum):
    PLATFORM = "platform"
    TENANT = "tenant"

    def __str__(self) -> str:
        return str(self.value)
