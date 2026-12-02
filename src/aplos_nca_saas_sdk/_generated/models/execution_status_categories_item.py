from enum import Enum


class ExecutionStatusCategoriesItem(str, Enum):
    INFO = "info"
    ISSUES = "issues"
    WARNINGS = "warnings"

    def __str__(self) -> str:
        return str(self.value)
