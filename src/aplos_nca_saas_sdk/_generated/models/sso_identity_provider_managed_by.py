from enum import Enum


class SsoIdentityProviderManagedBy(str, Enum):
    API = "api"
    IAC = "iac"

    def __str__(self) -> str:
        return str(self.value)
