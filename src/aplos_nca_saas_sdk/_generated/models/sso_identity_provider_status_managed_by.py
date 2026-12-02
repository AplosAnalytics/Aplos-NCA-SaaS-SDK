from enum import Enum


class SsoIdentityProviderStatusManagedBy(str, Enum):
    API = "api"
    IAC = "iac"

    def __str__(self) -> str:
        return str(self.value)
