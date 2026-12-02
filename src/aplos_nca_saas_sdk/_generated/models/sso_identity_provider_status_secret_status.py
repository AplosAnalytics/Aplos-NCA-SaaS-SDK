from enum import Enum


class SsoIdentityProviderStatusSecretStatus(str, Enum):
    CRITICAL = "critical"
    EXPIRED = "expired"
    OK = "ok"
    UNKNOWN = "unknown"
    WARNING = "warning"

    def __str__(self) -> str:
        return str(self.value)
