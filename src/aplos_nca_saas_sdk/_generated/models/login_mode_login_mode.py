from enum import Enum


class LoginModeLoginMode(str, Enum):
    BOTH = "both"
    PASSWORD = "password"
    SSO = "sso"

    def __str__(self) -> str:
        return str(self.value)
