from enum import Enum


class SsoDiscoveryRequestPage(str, Enum):
    FORM = "form"
    HOME = "home"

    def __str__(self) -> str:
        return str(self.value)
