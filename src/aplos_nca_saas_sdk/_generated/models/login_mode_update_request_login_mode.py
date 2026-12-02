from enum import Enum


class LoginModeUpdateRequestLoginMode(str, Enum):
    BOTH = "both"
    PASSWORD = "password"
    SSO = "sso"

    def __str__(self) -> str:
        return str(self.value)
