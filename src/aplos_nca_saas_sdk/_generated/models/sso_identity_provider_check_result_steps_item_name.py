from enum import Enum


class SsoIdentityProviderCheckResultStepsItemName(str, Enum):
    CREDENTIALS = "credentials"
    DIRECTORY = "directory"

    def __str__(self) -> str:
        return str(self.value)
