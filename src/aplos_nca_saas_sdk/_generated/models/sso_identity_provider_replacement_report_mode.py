from enum import Enum


class SsoIdentityProviderReplacementReportMode(str, Enum):
    CREATE = "create"
    REVERSE = "reverse"

    def __str__(self) -> str:
        return str(self.value)
