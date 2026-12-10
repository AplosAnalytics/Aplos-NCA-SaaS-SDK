from enum import Enum


class SsoIdentityProviderReplacementReportOldProviderAction(str, Enum):
    DELETE = "delete"
    DISABLE = "disable"

    def __str__(self) -> str:
        return str(self.value)
