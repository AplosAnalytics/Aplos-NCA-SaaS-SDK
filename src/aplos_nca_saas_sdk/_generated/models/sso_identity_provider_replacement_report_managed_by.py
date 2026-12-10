from enum import Enum


class SsoIdentityProviderReplacementReportManagedBy(str, Enum):
    API = "api"
    IAC = "iac"

    def __str__(self) -> str:
        return str(self.value)
